from pathlib import Path
import pickle

from langchain_community.vectorstores import FAISS


class FAISSVectorStore:

    def __init__(self, index_path: str = "data/vector_store"):
        self.index_path = Path(index_path)

    def create_vectorstore(self, chunks, embeddings):
        return FAISS.from_documents(
            documents=chunks,
            embedding=embeddings
        )

    def save(self, vectorstore, chunks):
        self.index_path.mkdir(parents=True, exist_ok=True)

        vectorstore.save_local(str(self.index_path))

        with open(self.index_path / "documents.pkl", "wb") as f:
            pickle.dump(chunks, f)

    def load(self, embeddings):
        return FAISS.load_local(
            str(self.index_path),
            embeddings,
            allow_dangerous_deserialization=True
        )

    def load_documents(self):
        with open(self.index_path / "documents.pkl", "rb") as f:
            return pickle.load(f)