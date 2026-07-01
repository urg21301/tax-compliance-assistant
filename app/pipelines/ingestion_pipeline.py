from app.chunkers.text_chunker import TextChunker
from app.embeddings.embedding_generator import EmbeddingGenerator
from app.loaders.pdf_loader import PDFLoader


class IngestionPipeline:
    """
    Orchestrates the document ingestion workflow.

    Pipeline:
        Load PDFs
            ↓
        Chunk Documents
            ↓
        Generate Embeddings
            ↓
        Return processed artifacts
    """

    def __init__(self, data_dir: str = "data/raw"):
        self.loader = PDFLoader(data_dir)
        self.chunker = TextChunker()
        self.embedding_generator = EmbeddingGenerator()

    def run(self):
        print("Loading documents...")
        documents = self.loader.load_documents()

        print(f"Loaded {len(documents)} pages.")

        print("Chunking documents...")
        chunks = self.chunker.split_documents(documents)

        print(f"Generated {len(chunks)} chunks.")

        print("Loading embedding model...")
        embeddings = self.embedding_generator.get_embeddings()

        return chunks, embeddings