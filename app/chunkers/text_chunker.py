from typing import List

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class TextChunker:
    """
    Splits LangChain Document objects into smaller chunks
    while preserving metadata.
    """

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

    def split_documents(
        self,
        documents: List[Document]
    ) -> List[Document]:

        chunks = self.splitter.split_documents(documents)
        from pathlib import Path

        for i, chunk in enumerate(chunks):
            source = Path(chunk.metadata.get("source", ""))

            chunk.metadata["document_name"] = source.stem
            chunk.metadata["chunk_id"] = f"{source.stem}_{i}"
            
        return chunks