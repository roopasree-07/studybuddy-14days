
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

question = "Explain AI using a funny cricket example."

for temp in [0, 1]:

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temp,
        max_tokens=250
    )

    reply = llm.invoke([
        ("system", "You are a funny cricket-loving friend."),
        ("human", question)
    ])

    print("\nTemperature:", temp)
    print(reply.content)
