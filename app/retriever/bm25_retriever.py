import re
from rank_bm25 import BM25Okapi

from app.vectorstore.faiss_store import FAISSVectorStore


class BM25Retriever:

    def __init__(self):

        self.documents = FAISSVectorStore().load_documents()

        self.tokenized_docs = [
            re.findall (r"\w+", doc.page_content.lower())
            for doc in self.documents
        ]

        self.bm25 = BM25Okapi(self.tokenized_docs)

    def retrieve(self, query, k=5):

        tokenized_query = re.findall(r"\w+", query.lower())

        scores = self.bm25.get_scores(tokenized_query)
        best = max(scores)
        print(f"Best BM25 score: {best}")
        ranked = sorted(
            zip(scores, self.documents),
            key=lambda x: x[0],
            reverse=True
        )

        return [doc for _, doc in ranked[:k]]