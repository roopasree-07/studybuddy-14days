
import time
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

models = {
    "Large Groq": ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
        temperature=0
    ),

    "Small Groq": ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0
    ),

    "Local Ollama": ChatOllama(
        model="llama3.2",
        temperature=0
    )
}

prompts = [
    "What is Generative AI? Explain in one line.",

    "Explain Machine Learning with one real-life example.",

    "What is the difference between AI and Deep Learning?"
]

for prompt in prompts:

    print("\nQUESTION:", prompt)

    for name, model in models.items():

        start = time.time()

        try:
            answer = model.invoke(prompt).content

            duration = time.time() - start

            print("\nMODEL:", name)
            print("TIME:", round(duration, 2), "seconds")
            print("ANSWER:", answer)

        except Exception as e:
            print(name, "ERROR:", e)
