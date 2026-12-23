
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature=0.3):

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":

        return ChatGroq(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
            temperature=temperature,
            max_tokens=500
        )

    elif provider == "ollama":

        return ChatOllama(
            model=os.getenv("OLLAMA_MODEL", "llama3.2"),
            temperature=temperature
        )

    else:
        raise ValueError("Unsupported LLM provider")
