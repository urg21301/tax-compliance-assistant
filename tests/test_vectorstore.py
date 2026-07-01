from app.pipelines.ingestion_pipeline import IngestionPipeline
from app.vectorstore.faiss_store import FAISSVectorStore

pipeline = IngestionPipeline()

chunks, embeddings = pipeline.run()

store = FAISSVectorStore()

vector_db = store.create_vectorstore(
    chunks,
    embeddings
)

store.save(vector_db, chunks)

print("✅ Vector database created successfully.")