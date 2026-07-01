from pydantic import BaseModel


class Source(BaseModel):
    document: str
    page: int


class RAGResponse(BaseModel):
    answer: str
    sources: list[Source]