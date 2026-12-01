import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv() 

# Google Gemini API Key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

# Project folders
UPLOAD_FOLDER = "uploaded_pdfs"
VECTOR_FOLDER = "vector_store"
HASH_FILE = "file_hashes.json"

# Create folders if they don't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(VECTOR_FOLDER, exist_ok=True)

# Embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Gemini model
LLM_MODEL = "gemini-3.1-flash-lite"

# Chunk settings
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Retriever settings
TOP_K = 3
