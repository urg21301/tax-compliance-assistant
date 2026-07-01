from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="Tax Compliance Assistant API",
    description="Hybrid RAG API for answering Indian Income Tax questions.",
    version="1.0.0",
)

app.include_router(router)