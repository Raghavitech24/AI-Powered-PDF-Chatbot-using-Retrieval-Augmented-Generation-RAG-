import os
import shutil
from fastapi import HTTPException
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from api.config import (
    UPLOAD_FOLDER,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    VECTOR_FOLDER
)
from api.services.hash_service import (
    get_file_hash,
    load_hashes,
    save_hashes
)
from api.services.vector_service import VectorService
class PDFService:
    """
    Handles all PDF processing operations.

    Responsibilities:
    - Save uploaded PDF
    - Generate MD5 hash
    - Detect duplicate PDFs
    - Load PDF
    - Split into chunks
    - Create or update FAISS vector database
    """
    def __init__(self, session_id):
        from uuid import UUID

        try:
            self.session_id = str(UUID(session_id))
        except ValueError:
            raise HTTPException(
                status_code=400,
                detail="Invalid session ID."
            )

        self.upload_folder = os.path.join(
            UPLOAD_FOLDER,
            self.session_id
        )

        self.hash_file = os.path.join(
            self.upload_folder,
            "file_hashes.json"
        )

        os.makedirs(self.upload_folder, exist_ok=True)

        self.vector_service = VectorService(
            vector_folder=os.path.join(
                VECTOR_FOLDER,
                self.session_id
            )
        )
    def upload_pdf(self, uploaded_file):
        """
        Upload and process a PDF.

        Args:
            uploaded_file (UploadFile)

        Returns:
            dict
        """
        # -----------------------------
        # Validate uploaded file
        # -----------------------------
        if not uploaded_file.filename.lower().endswith(".pdf"):
            raise HTTPException(
        status_code=400,
        detail="Unsupported file type. Please upload a PDF (.pdf) file only."
    )
        # Load existing hashes
        file_hashes = load_hashes()
        # -----------------------------
        # Generate easy-to-read file_id
        # -----------------------------
        base_name = os.path.splitext(uploaded_file.filename)[0]
        base_name = base_name.lower().replace(" ", "_")

        count = 1
        while f"{base_name}_{count:03d}" in file_hashes:
            count += 1
        file_id = f"{base_name}_{count:03d}"
        # -----------------------------
        # Save uploaded PDF
        # -----------------------------
        pdf_path = os.path.join(
           UPLOAD_FOLDER,
           f"{base_name}.pdf"
        )
        print("Is UPLOAD_FOLDER a directory?", os.path.isdir(UPLOAD_FOLDER))
        print("Is UPLOAD_FOLDER a file?", os.path.isfile(UPLOAD_FOLDER))
        print("pdf_path =", pdf_path)
        print(repr(pdf_path))

        with open(pdf_path, "wb") as buffer:
            shutil.copyfileobj(uploaded_file.file, buffer)
        # -----------------------------
        # Generate file hash
        # -----------------------------
        file_hash = get_file_hash(pdf_path)
        # -----------------------------
        # Check duplicate PDF
        # -----------------------------
        for existing_file_id, info in file_hashes.items():
            if info["hash"] == file_hash:
                os.remove(pdf_path)
                return {
                    "status": "duplicate",
                    "message": "This PDF has already been embedded.",
                }
        # -----------------------------
        # Load PDF
        # -----------------------------
        loader = PyPDFLoader(pdf_path)
        pages = loader.load()
        # -----------------------------
        # Split PDF
        # -----------------------------
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )
        documents = splitter.split_documents(pages)
        # -----------------------------
        # Create Vector Database
        # -----------------------------
        self.vector_service.create_vector_db(
            documents
        )
        # -----------------------------
        # Save hash
        # -----------------------------
        file_hashes[file_id] = {
            "filename": uploaded_file.filename,
            "hash": file_hash
        }
        save_hashes(file_hashes)
        return {
            "status": "success",
            "message": "PDF embedded successfully.",
        }
    def database_exists(self):
        """
        Check if vector database exists.

        Returns:
            bool
        """
        return self.vector_service.has_database()
    def get_retriever(self):
        """
        Return FAISS retriever.

        Returns:
            Retriever
        """
        return self.vector_service.get_retriever()