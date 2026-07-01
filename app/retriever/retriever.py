from app.vectorstore.faiss_store import FAISSVectorStore


class Retriever:

    def __init__(self, embeddings):
        self.store = FAISSVectorStore()
        self.vectorstore = self.store.load(embeddings)

    def retrieve(self, query, k=5):
        return self.vectorstore.similarity_search(
            query=query,
            k=k
        )