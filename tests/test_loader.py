from app.loaders.pdf_loader import PDFLoader


loader = PDFLoader("data/raw")

documents = loader.load_documents()

print(f"\nLoaded {len(documents)} pages.\n")

print(documents[0].page_content[:500])

print("\nMetadata:\n")

print(documents[0].metadata)