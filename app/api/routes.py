from fastapi import APIRouter

from app.api.schemas import QuestionRequest, QuestionResponse
from app.rag.rag_chain import RAGChain

router = APIRouter()

rag = RAGChain()


@router.post("/ask", response_model=QuestionResponse)
def ask(request: QuestionRequest):

    response = rag.invoke(request.question)

    return QuestionResponse(
        answer=response.answer,
        sources=response.sources
    )