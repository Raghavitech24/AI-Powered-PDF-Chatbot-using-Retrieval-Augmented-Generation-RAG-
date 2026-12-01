# 🤖 AI-Powered PDF Chatbot using Retrieval-Augmented Generation (RAG)

An intelligent PDF chatbot that allows users to interact with PDF documents and retrieve relevant information using **Retrieval-Augmented Generation (RAG)**.

The application processes uploaded PDF documents, generates embeddings, stores vector representations, and retrieves relevant information to provide context-aware answers to user queries.

## 🚀 Project Overview

The AI-Powered PDF Chatbot is designed to make document interaction easier and more efficient.

Instead of manually searching through lengthy PDF documents, users can upload their PDFs and ask questions in natural language. The system retrieves relevant content from the documents and uses it to generate meaningful responses.

## ✨ Key Features

- 📄 **PDF Upload:** Allows users to upload PDF documents.
- 💬 **Interactive Chatbot:** Ask questions about uploaded PDF documents.
- 🔍 **Semantic Search:** Retrieves relevant document content based on user queries.
- 🧠 **Retrieval-Augmented Generation (RAG):** Uses retrieved document context to generate answers.
- 🔗 **Text Embeddings:** Converts document content into vector representations.
- ⚡ **FAISS Vector Search:** Supports efficient similarity-based retrieval.
- 🔐 **File Hashing:** Includes a file hashing service for document tracking.
- 🧩 **Modular Backend:** Separates API routes and document-processing services.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI (if used) | API development |
| FAISS | Vector similarity search |
| Embeddings | Text vectorization |
| RAG | Context-aware question answering |
| PDF Processing | Extracting text from PDF documents |

*Add or modify technologies based on the actual libraries used in your implementation.*

## 📁 Project Structure

```text
chatbot-api/
│
├── api/
│   ├── backend/
│   │   ├── main.py
│   │   └── models.py
│   │
│   ├── services/
│   │   ├── embedding_service.py
│   │   ├── hash_service.py
│   │   ├── pdf_service.py
│   │   ├── rag_service.py
│   │   └── vector_service.py
│   │
│   ├── __init__.py
│   ├── config.py
│   └── routes.py
│
├── frontend/
│   └── app.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
https://github.com/Raghavitech24/AI-Powered-PDF-Chatbot-using-Retrieval-Augmented-Generation-RAG-.git
```

### 2. Navigate to the Project Directory

```bash
cd chatbot-api
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root.

Add the environment variables required by the application.

Refer to `.env.example` for the required variable names.

**Important:** Never upload your actual `.env` file or API keys to GitHub.

## ▶️ Running the Application

Start the backend and frontend using the entry points and commands configured in your project.

Refer to the application configuration and dependencies for the exact startup commands.

## 🔄 How It Works

The application follows a Retrieval-Augmented Generation workflow:

1. **PDF Upload:** The user uploads a PDF document.
2. **Text Extraction:** Text is extracted from the uploaded document.
3. **Text Embedding:** Extracted text is converted into numerical vector representations.
4. **Vector Storage:** Embeddings are stored in the FAISS vector store.
5. **User Query:** The user asks a question through the chatbot interface.
6. **Similarity Search:** The system retrieves relevant document content.
7. **Response Generation:** The RAG service uses the retrieved context to generate an answer.
8. **Display Response:** The chatbot presents the generated response to the user.

## 🧠 RAG Architecture

```text
       PDF Document
             |
             v
       Text Extraction
             |
             v
       Text Chunking
             |
             v
      Embedding Generation
             |
             v
       FAISS Vector Store
             |
             |
       User Question
             |
             v
       Query Embedding
             |
             v
       Similarity Search
             |
             v
     Relevant Document Context
             |
             v
      LLM Response Generation
             |
             v
       Chatbot Answer
```

## 🔒 Security and Data Management

- Environment variables are used for sensitive configuration.
- API keys and credentials should never be committed to the repository.
- User-uploaded PDF documents are excluded from Git tracking.
- Generated vector-store files are excluded from Git tracking.
- Python virtual environment files are excluded from Git tracking.

## 🎯 Project Objective

The main objective of this project is to simplify information retrieval from PDF documents using AI-powered conversational interactions.

It demonstrates the application of document processing, vector embeddings, semantic search, and Retrieval-Augmented Generation in a practical chatbot application.

## 👩‍💻 Author

G.Raja Raghavi

GitHub: https://github.com/Raghavitech24/

---

⭐ If you find this project interesting, feel free to explore the repository and provide feedback!


