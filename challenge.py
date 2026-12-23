
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3,
    max_tokens=400
)

question = "Explain Artificial Intelligence with a real-world example."

personalities = [
    "You are a patient teacher. Explain in simple language with one example.",

    "You are a strict examiner. Give a short, precise and formal answer.",

    "You are a funny cricket-loving friend. Explain AI using a cricket example. Give a complete answer."
]

for personality in personalities:

    print("\n" + "=" * 50)
    print("PERSONALITY:", personality)

    reply = llm.invoke([
        ("system", personality),
        ("human", question)
    ])

    print("\nAI RESPONSE:")
    print(repr(reply.content))

    if not reply.content:
        print("No text response received. Please try again.")
