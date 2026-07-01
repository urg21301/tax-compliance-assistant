import os

from dotenv import load_dotenv

load_dotenv()


class Settings:

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    GROQ_MODEL = os.getenv(
        "GROQ_MODEL",
        "llama-3.3-70b-versatile"
    )

    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "BAAI/bge-small-en-v1.5"
    )

    TOP_K = int(
        os.getenv("TOP_K", 5)
    )

    TEMPERATURE = float(
        os.getenv("TEMPERATURE", 0)
    )


settings = Settings() 