from app.chunkers.text_chunker import TextChunker
from app.loaders.pdf_loader import PDFLoader

loader = PDFLoader("data/raw")

documents = loader.load_documents()

chunker = TextChunker()

chunks = chunker.split_documents(documents)

print(f"Original pages : {len(documents)}")
print(f"Chunks created : {len(chunks)}")

print()

print(chunks[0].metadata)

print()

print(chunks[0].page_content[:500])