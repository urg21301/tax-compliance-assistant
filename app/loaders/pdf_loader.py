from pathlib import Path
from typing import List

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_core.documents import Document


class PDFLoader:
    """
    Loads all PDF documents from a directory.
    """

    def __init__(self, data_dir: str):
        self.data_dir = Path(data_dir)

    def load_documents(self) -> List[Document]:
        documents = []

        pdf_files = sorted(self.data_dir.glob("*.pdf"))

        if not pdf_files:
            raise FileNotFoundError(
                f"No PDF files found in {self.data_dir}"
            )

        for pdf in pdf_files:
            print(f"Loading: {pdf.name}")

            loader = PyMuPDFLoader(str(pdf))
            docs = loader.load()

            documents.extend(docs)

        return documents