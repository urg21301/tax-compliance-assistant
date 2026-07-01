from app.rag.rag_chain import RAGChain


def main():
    rag = RAGChain()

    print("=" * 60)
    print("Tax & Compliance Assistant")
    print("Type 'exit' to quit.")
    print("=" * 60)

    while True:
        question = input("\nYou: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        response = rag.invoke(question)

        print("\nAssistant:\n")
        print(response.answer)

        print("\nSources:")
        for source in response.sources:
            print(f"- {source.document} (Page {source.page})")


if __name__ == "__main__":
    main()