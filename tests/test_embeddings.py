from app.embeddings.embedding_generator import EmbeddingGenerator

generator = EmbeddingGenerator()

embeddings = generator.get_embeddings()

vector = embeddings.embed_query(
    "What is Section 80C?"
)

print(f"Embedding dimension: {len(vector)}")
print(vector[:10])