import os

from dotenv import load_dotenv
from groq import Groq
from app.config.settings import settings


class GroqClient:
    """
    Wrapper around the Groq API.
    """

    def __init__(self):

        load_dotenv()

        api_key=settings.GROQ_API_KEY

        if not api_key:
            raise ValueError("GROQ_API_KEY not found in .env")

        self.client = Groq(api_key=api_key)

        self.model = settings.GROQ_MODEL

    def generate(self, prompt: str) -> str:

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            temperature=0.2,
        )

        return response.choices[0].message.content