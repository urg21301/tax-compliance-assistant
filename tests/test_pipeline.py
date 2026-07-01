from app.pipelines.ingestion_pipeline import IngestionPipeline

pipeline = IngestionPipeline()

chunks, embeddings = pipeline.run()

print()
print("Pipeline executed successfully.")
print(f"Total chunks: {len(chunks)}")

vector = embeddings.embed_query(
    "What is Section 80C?"
)

print(f"Embedding Dimension: {len(vector)}")