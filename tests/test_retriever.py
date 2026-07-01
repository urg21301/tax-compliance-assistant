from app.embeddings.embedding_generator import EmbeddingGenerator
from app.retriever.hybrid_retriever import HybridRetriever

embeddings = EmbeddingGenerator().get_embeddings()

retriever = HybridRetriever(embeddings)

query = "Rule 18BBB"

documents = retriever.retrieve(query, k=5)

for i, doc in enumerate(documents, 1):
    print("=" * 80)
    print(f"Result {i}")
    print(doc.metadata)
    print()
    print(doc.page_content[:1000])