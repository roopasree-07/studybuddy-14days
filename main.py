
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load API key
load_dotenv()

# Connect to Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3,
    max_tokens=200
)

# Ask a question
reply = llm.invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines.")
])

# Display response
print("\nMy First LLM Response:")
print(reply.content)
