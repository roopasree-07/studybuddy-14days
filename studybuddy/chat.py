
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are StudyBuddy, a friendly study assistant.

    1. Explain topics in simple language.
    2. Encourage learners.
    3. Give easy examples.
    4. Ask one question at the end of explanations.
    """
)

MAX_HISTORY = 10


def chat(history, user_text):

    llm = get_llm()

    if not history:
        history = [SYSTEM_MESSAGE]

    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)

    history.append(reply)

    # Keep system message and last 10 messages
    history = [history[0]] + history[-MAX_HISTORY:]

    return reply.content, history
