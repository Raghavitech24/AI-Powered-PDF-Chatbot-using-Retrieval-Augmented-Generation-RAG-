from fastapi import APIRouter, File, Header, HTTPException, UploadFile

from api.backend.models import AnswerResponse, QuestionRequest, UploadResponse
from api.services.pdf_service import PDFService
from api.services.rag_service import RAGService

router = APIRouter()
pdf_service = PDFService()
rag_service = RAGService(pdf_service)


@router.get("/health")
async def health_check():
    return {"status": "ok"}


@router.post("/upload", response_model=UploadResponse)
async def upload_pdf(
    file: UploadFile = File(...),
    session_id: str = Header(..., alias="X-Session-ID")
):
    try:
        pdf_service = PDFService(session_id=session_id)
        result = pdf_service.upload_pdf(file)
        return UploadResponse(**result)
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@router.post("/ask", response_model=AnswerResponse)
async def ask_question(
    request: QuestionRequest,
    session_id: str = Header(..., alias="X-Session-ID")
):
    try:
        pdf_service = PDFService(session_id=session_id)
        rag_service = RAGService(pdf_service)
        answer = rag_service.ask_question(request.question)
        return AnswerResponse(answer=answer)
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
