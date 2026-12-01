from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router

app = FastAPI(
    title="PDF RAG Chatbot API",
    description="FastAPI backend for the PDF RAG Chatbot",
    version="1.0.0"
)
# Allow frontend applications (Streamlit, React, Flutter, etc.)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Restrict this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Register API routes
app.include_router(router)
