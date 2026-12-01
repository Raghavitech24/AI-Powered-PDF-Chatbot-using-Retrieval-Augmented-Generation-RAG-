from pydantic import BaseModel

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str

class UploadResponse(BaseModel):
    status: str
    message: str
    
class FileInfoResponse(BaseModel):
    filename: str
    