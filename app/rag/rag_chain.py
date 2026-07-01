from app.embeddings.embedding_generator import EmbeddingGenerator
from app.llm.groq_client import GroqClient
from app.models.rag_response import RAGResponse, Source
from app.prompts.prompt_template import SYSTEM_PROMPT
from app.retriever.hybrid_retriever import HybridRetriever


class RAGChain:
    """
    End-to-end Retrieval Augmented Generation pipeline.
    """

    def __init__(self):

        print("Step 1: Loading embeddings...")
        embeddings = EmbeddingGenerator().get_embeddings()

        print("Step 2: Loading retriever...")
        self.retriever = HybridRetriever(embeddings)

        print("Step 3: Loading Groq...")
        self.llm = GroqClient()

        print("Step 4: RAG Chain Ready!")

    def invoke(self, question: str) -> RAGResponse:

        # Retrieve relevant documents
        documents = self.retriever.retrieve(question)

        print("\nRetrieved Chunks:\n")

        for i, doc in enumerate(documents, 1):
            print("=" * 80)
            print(f"Chunk {i}")
            print(doc.metadata)
            print(doc.page_content[:1000])

        # Build context
        context = "\n\n".join(
            doc.page_content for doc in documents
        )
        print("\n================ CONTEXT ================\n")
        print(context)
        print("\n=========================================\n")
        # Create prompt
        prompt = SYSTEM_PROMPT.format(
            context=context,
            question=question
        )
        print("\n" + "="*100)
        print(prompt)
        print("="*100)
        # Generate answer
        answer = self.llm.generate(prompt)

        # Remove duplicate sources
        sources = []
        seen = set()

        for doc in documents:
            key = (
                doc.metadata["document_name"],
                doc.metadata["page"]
            )

            if key not in seen:
                seen.add(key)

                sources.append(
                    Source(
                        document=doc.metadata["document_name"],
                        page=doc.metadata["page"] + 1
                    )
                )

        return RAGResponse(
            answer=answer,
            sources=sources
        )