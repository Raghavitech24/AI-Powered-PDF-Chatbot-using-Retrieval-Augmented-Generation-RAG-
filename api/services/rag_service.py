from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.chains.retrieval_qa.base import RetrievalQA
from langchain_core.prompts import ChatPromptTemplate
from api.config import (
    GOOGLE_API_KEY,
    LLM_MODEL
)
from api.services.pdf_service import PDFService
class RAGService:
    def __init__(self, pdf_service):

        self.pdf_service = pdf_service

        self.llm = ChatGoogleGenerativeAI(
            model=LLM_MODEL,
            google_api_key=GOOGLE_API_KEY,
            temperature=0
        )
        self.prompt = ChatPromptTemplate.from_template(
            """
You are a helpful PDF assistant.

Use ONLY the information from the uploaded PDF.

Context:
{context}

Question:
{question}

Rules:

1. Answer ONLY using the PDF.

2. If the answer is not present in the PDF, reply exactly:

"I couldn't find that information in the uploaded PDF."

3. If the question is unrelated to the uploaded PDF, reply exactly:

"I'm sorry, I can only answer questions related to the uploaded PDF."
"""
        )

    def ask_question(self, question):
        print("=" * 50)
        print("Received Question:", question)

        if not self.pdf_service.database_exists():
            print("Database not found")
            return "No PDF has been uploaded."

        print("Database exists")

        retriever = self.pdf_service.get_retriever()
        print("Retriever loaded")

        qa = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=retriever,
            chain_type_kwargs={
                "prompt": self.prompt
            }
        )

        print("Calling Gemini...")

        result = qa.invoke({"query": question})

        print("Gemini responded")

        answer = result["result"]

        print("Answer:", answer)

        return answer