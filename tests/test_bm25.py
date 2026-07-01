from app.retriever.bm25_retriever import BM25Retriever

retriever = BM25Retriever()

results = retriever.retrieve("Rule 18BBB", k=5)

for i, doc in enumerate(results, 1):
    print("=" * 80)
    print(f"Result {i}")
    print(doc.metadata)
    print(doc.page_content[:800])