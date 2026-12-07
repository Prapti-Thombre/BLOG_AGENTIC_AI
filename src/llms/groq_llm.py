from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from pathlib import Path


class GroqLLM:
    def __init__(self):
        env_path = Path(__file__).resolve().parents[2] / ".env"
        load_dotenv(dotenv_path=env_path)

    def get_llm(self):
        self.groq_api_key = os.getenv("GROQ_API_KEY")

        if not self.groq_api_key:
            raise ValueError("GROQ_API_KEY not found in .env file")

        llm = ChatGroq(
            api_key=self.groq_api_key,
            model="openai/gpt-oss-20b"
        )

        return llm