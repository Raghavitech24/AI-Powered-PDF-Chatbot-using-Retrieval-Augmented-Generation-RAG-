# 📚 AI-Powered PDF Chatbot using Retrieval-Augmented Generation (RAG)

An AI-powered PDF chatbot that allows users to upload PDF documents and
ask questions based on their content. Built using Python, FastAPI,
Streamlit, LangChain, Google Gemini, Hugging Face embeddings, and FAISS.

## 🚀 Project Overview

This project implements a Retrieval-Augmented Generation (RAG)
application that enables users to interact with PDF documents through a
conversational interface.

Instead of relying only on the language model's pre-trained knowledge,
the application retrieves relevant information from an uploaded PDF and
uses that context to generate answers.

The application consists of: - **Streamlit:** Interactive frontend. -
**FastAPI:** Backend REST API. - **LangChain:** Document processing and
RAG pipeline. - **Google Gemini:** AI-powered answer generation. -
**Hugging Face:** Text embedding generation. - **FAISS:** Vector storage
and similarity search.

## 🖥️ Application Screenshot

Here is a preview of the working PDF RAG Chatbot application.

![PDF RAG Chatbot](screenshots/pdf-rag-chatbot.png)

### Features Demonstrated

-   PDF document upload.
-   Duplicate PDF detection.
-   Interactive question-answering interface.
-   AI-generated answers based on PDF content.
-   Chat history display.

## ✨ Key Features

-   Upload PDF documents through a Streamlit interface.
-   Extract text from PDF documents.
-   Split extracted text into smaller chunks.
-   Generate vector embeddings using Hugging Face.
-   Store and retrieve document embeddings using FAISS.
-   Detect duplicate PDF uploads using MD5 file hashing.
-   Ask natural-language questions about uploaded PDF content.
-   Retrieve relevant document chunks using similarity search.
-   Generate context-based answers using Google Gemini.
-   Maintain chat history during the application session.
-   Clear chat history using the Clear Chat option.
-   REST API integration between Streamlit and FastAPI.

## 🛠️ Technologies Used

  Technology              Purpose
  ----------------------- ---------------------------------
  Python                  Core programming language
  Streamlit               Frontend interface
  FastAPI                 Backend API
  Uvicorn                 ASGI server
  LangChain               RAG pipeline
  Google Gemini           Large Language Model
  Hugging Face            Embedding generation
  Sentence Transformers   Text embeddings
  FAISS                   Vector database
  PyPDF                   PDF text extraction
  Transformers            Machine learning model support
  PyTorch                 Deep learning framework
  python-dotenv           Environment variable management
  Requests                HTTP communication

## 🧠 RAG Architecture

The application follows a Retrieval-Augmented Generation workflow.

### 1. PDF Processing Pipeline

1.  **PDF Upload:** The user uploads a PDF through the Streamlit
    frontend.
2.  **PDF Validation:** The backend validates the uploaded file.
3.  **Duplicate Detection:** An MD5 hash is generated to identify
    duplicate documents.
4.  **Text Extraction:** PyPDFLoader extracts text from PDF pages.
5.  **Text Chunking:** RecursiveCharacterTextSplitter divides the
    extracted text into smaller chunks.
6.  **Embedding Generation:** Hugging Face converts document chunks into
    numerical vector representations.
7.  **Vector Storage:** FAISS stores the generated embeddings for
    similarity search.

### 2. Question Answering Pipeline

1.  The user submits a question through the Streamlit interface.
2.  FastAPI receives the question.
3.  The embedding model converts the question into a vector.
4.  FAISS retrieves the top 3 relevant document chunks.
5.  LangChain RetrievalQA combines the retrieved context with the
    question.
6.  Google Gemini generates an answer based on the supplied context.
7.  The answer is returned through FastAPI and displayed in Streamlit.

## ⚙️ Model and Configuration Settings

  Configuration     Value
  ----------------- ------------------------------------------
  LLM Provider      Google Gemini
  LLM Model         `gemini-3.1-flash-lite`
  Embedding Model   `sentence-transformers/all-MiniLM-L6-v2`
  Chunk Size        1000 characters
  Chunk Overlap     200 characters
  Retrieval Top K   3
  Vector Database   FAISS

These settings are configured in `api/config.py`.

## 🔍 Vector Database and Semantic Search

The application uses FAISS (Facebook AI Similarity Search) to store and
retrieve document embeddings.

-   Hugging Face embeddings convert text into numerical vectors.
-   FAISS stores the generated vectors locally.
-   Similarity search retrieves relevant document chunks.
-   The retriever returns up to three relevant chunks for each question.
-   Retrieved context is passed to Google Gemini for answer generation.

## 📄 PDF Processing and Document Management

The PDF processing service handles document preparation.

-   **PDF Validation:** Accepts PDF files and rejects unsupported file
    extensions.
-   **Duplicate Detection:** Generates MD5 hashes to identify duplicate
    files.
-   **Text Extraction:** Uses LangChain's PyPDFLoader.
-   **Text Chunking:** Uses RecursiveCharacterTextSplitter.
-   **Vector Storage:** Passes document chunks to the FAISS vector
    service.
-   **Metadata Management:** Stores filenames and hashes for duplicate
    detection.

## 🔗 API Endpoints

The FastAPI backend provides the following REST API endpoints:

  Method   Endpoint    Description
  -------- ----------- --------------------------------------------
  GET      `/health`   Checks backend health
  POST     `/upload`   Uploads and processes a PDF
  POST     `/ask`      Accepts a question and generates an answer

### API Documentation

FastAPI interactive documentation:

`http://127.0.0.1:8000/docs`

## 🛡️ Context-Based Answer Generation

The application uses a custom prompt to instruct Google Gemini to answer
using only the information provided in the retrieved PDF context.

The application defines specific fallback responses:

**When information is unavailable:**

> I couldn't find that information in the uploaded PDF.

**When a question is unrelated to the PDF:**

> I'm sorry, I can only answer questions related to the uploaded PDF.

This helps keep responses focused on the uploaded document.

## 📂 Project Structure

``` text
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
├── screenshots/
│   └── pdf-rag-chatbot.png
│
├── uploaded_pdfs/
├── vector_store/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

**Note:** `uploaded_pdfs/`, `vector_store/`, and `file_hashes.json` are
generated during application execution. They should not be committed to
GitHub.

## 💻 Installation and Setup

### 1. Clone the Repository

``` bash
git clone https://github.com/Raghavitech24/AI-Powered-PDF-Chatbot-using-Retrieval-Augmented-Generation-RAG-.git
```

Navigate to the project directory:

``` bash
cd AI-Powered-PDF-Chatbot-using-Retrieval-Augmented-Generation-RAG-
```

### 2. Create a Virtual Environment

``` bash
python -m venv venv
```

Activate the environment.

**Windows:**

``` bash
venv\Scripts\activate
```

**Linux / macOS:**

``` bash
source venv/bin/activate
```

### 3. Install Dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Google Gemini API key:

``` env
GOOGLE_API_KEY=your_google_api_key_here
```

Get an API key from Google AI Studio:

https://aistudio.google.com/apikey

**Important:** Never upload your actual `.env` file or API key to
GitHub.

### 5. Run the FastAPI Backend

Open a terminal in the project root directory.

Run:

``` bash
uvicorn api.backend.main:app --reload
```

The backend will start at:

`http://127.0.0.1:8000`

FastAPI interactive API documentation:

`http://127.0.0.1:8000/docs`

### 6. Run the Streamlit Frontend

Open a second terminal in the project root directory.

Activate the virtual environment and run:

``` bash
streamlit run frontend/app.py
```

The Streamlit application will open in your browser.

**Note:** Start the FastAPI backend before launching the Streamlit
frontend.

## 🔐 Security and Data Management

-   Google Gemini API credentials are loaded through environment
    variables.
-   `.env` is excluded from Git tracking.
-   Uploaded PDF files and generated vector database files are excluded
    from Git tracking.
-   Duplicate document detection uses MD5 hashing.
-   FAISS indexes should only be loaded from trusted
    application-generated files.

## 🎯 Project Objective

The objective of this project is to demonstrate the practical
implementation of Retrieval-Augmented Generation for document-based
question answering.

It combines modern AI technologies, semantic search, vector databases,
and API development to build an interactive PDF question-answering
application.

## 👩‍💻 Author

**G. Raja Raghavi**

GitHub: https://github.com/Raghavitech24/

------------------------------------------------------------------------

⭐ If you find this project interesting, feel free to explore the
repository!
