from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm


# Connect to the LLM
llm = get_llm()


# STEP 1: Create the explanation prompt
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])


# Build the explanation chain
explain_chain = explain_prompt | llm | StrOutputParser()


# STEP 2: Create the revision points prompt
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision bullet points:\n\n{text}"
)


# Build the complete study workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


# TEST: Run the workflow on three topics
if __name__ == "__main__":

    topics = [
        {"level": "college", "topic": "tokens"},
        {"level": "college", "topic": "temperature"},
        {"level": "college", "topic": "context window"}
    ]

    results = study_chain.batch(topics)

    for topic, result in zip(topics, results):
        print("\nTopic:", topic["topic"])
        print("Revision Points:")
        print(result)
        print("-----------------------------")
