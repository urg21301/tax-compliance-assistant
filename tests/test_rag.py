from app.rag.rag_chain import RAGChain

rag = RAGChain()

response = rag.invoke(
    "What is the Taxpayer Charter?"
)

print("\nANSWER\n")
print(response.answer)

print("\nSOURCES\n")

for source in response.sources:
    print(source.document)
    print(f"Page: {source.page}")