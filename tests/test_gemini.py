from app.llm.gemini_client import GeminiClient

llm = GeminiClient()

response = llm.generate(
    "Explain Retrieval-Augmented Generation in 5 lines."
)

print(response)