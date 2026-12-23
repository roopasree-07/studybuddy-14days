from studybuddy.llm import get_llm

llm = get_llm()

reply = llm.invoke([
    ("system", "You are a helpful AI study buddy."),
    ("human", "Give me three tips to learn Python.")
])

print("\nStudyBuddy Response:")
print(reply.content)