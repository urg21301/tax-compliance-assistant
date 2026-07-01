from app.llm.groq_client import GroqClient

llm = GroqClient()

response = llm.generate(
    "Explain Retrieval-Augmented Generation in five bullet points."
)

print(response)