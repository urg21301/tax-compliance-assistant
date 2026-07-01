from app.embeddings.embedding_generator import EmbeddingGenerator
from app.retriever.bm25_retriever import BM25Retriever
from app.retriever.retriever import Retriever


class HybridRetriever:

    def __init__(self, embeddings):

        self.faiss = Retriever(embeddings)

        self.bm25 = BM25Retriever()

    def retrieve(self, query, k=5):

        faiss_docs = self.faiss.retrieve(query, k)
        bm25_docs = self.bm25.retrieve(query, k)

        merged = []
        seen = set()

        for f_doc, b_doc in zip(faiss_docs, bm25_docs):

            for doc in (b_doc, f_doc):

                key = doc.metadata["chunk_id"]

                if key not in seen:
                    seen.add(key)
                    merged.append(doc)

        return merged[:k]