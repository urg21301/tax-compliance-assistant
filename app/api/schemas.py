from pydantic import BaseModel

from app.models.rag_response import Source


class QuestionRequest(BaseModel):
    question: str


class QuestionResponse(BaseModel):
    answer: str
    sources: list[Source]