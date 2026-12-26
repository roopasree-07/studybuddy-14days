
from studybuddy.chat import chat

history = []

while True:
    user_text = input("You: ")

    if user_text.lower() in {"quit", "exit"}:
        break

    reply, history = chat(history, user_text)

    print("StudyBuddy:", reply)
