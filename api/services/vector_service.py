import os
from langchain_community.vectorstores import FAISS
from api.config import VECTOR_FOLDER, TOP_K
from api.services.embedding_service import EmbeddingService
class VectorService:
    def __init__(self, vector_folder):
        self.vector_folder = vector_folder
        self.embedding = EmbeddingService.get_embedding()

    def get_vector_path(self):
        return self.vector_folder
    
    def load_vector_db(self):
        vector_path = self.get_vector_path()

        print("=" * 50)
        print("Loading from:", vector_path)

        index_path = os.path.join(vector_path, "index.faiss")

        print("Index exists:", os.path.exists(index_path))

        if os.path.exists(index_path):
            print("Loading FAISS...")
            return FAISS.load_local(
                vector_path,
                self.embedding,
                allow_dangerous_deserialization=True
            )
        print("No FAISS found")
        return None

    def create_vector_db(self, documents):
        db = FAISS.from_documents(
            documents,
            self.embedding
        )
        self.save_vector_db(db)
        return db

    def save_vector_db(self, db):
        vector_path = self.get_vector_path()

        print("=" * 50)
        print("Saving to:", vector_path)

        os.makedirs(vector_path, exist_ok=True)

        db.save_local(vector_path)

        print("Saved files:", os.listdir(vector_path))

    def get_retriever(self):
        db = self.load_vector_db()
        if db is None:
            return None
        return db.as_retriever(
            search_kwargs={
                "k": TOP_K
            }
        )
    def has_database(self):
        return self.load_vector_db() is not None

    def delete_database(self):
        vector_path = self.get_vector_path()
        if not os.path.exists(vector_path):
            return False
        for file in os.listdir(vector_path):
            os.remove(os.path.join(vector_path, file))
        os.rmdir(vector_path)
        print(vector_path)
        return True