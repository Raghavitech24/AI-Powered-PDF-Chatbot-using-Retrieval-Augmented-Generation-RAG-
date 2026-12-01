from langchain_huggingface import HuggingFaceEmbeddings
from api.config import EMBEDDING_MODEL

class EmbeddingService:
    """
    Singleton embedding model.
    HuggingFace embedding model.
    """
    _embedding = None

    @classmethod
    def get_embedding(cls):
        if cls._embedding is None:
            cls._embedding = HuggingFaceEmbeddings(
                model_name=EMBEDDING_MODEL
            )
        return cls._embedding