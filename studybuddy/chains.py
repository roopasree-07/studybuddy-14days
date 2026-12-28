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


def make_flashcards(topic):

    card_maker = get_llm().with_structured_output(
        FlashcardSet
    )

    result = card_maker.invoke(
        f"Generate exactly 5 beginner flashcards about {topic}. "
        "Make sure all questions and answers are factually correct."
    )

    return result

def make_quiz(topic):

    quiz_maker = get_llm().with_structured_output(
        QuizSet
    )

    result = quiz_maker.invoke(
        f"Generate exactly 3 beginner quiz questions about {topic}. "
        "Each question must have exactly 4 options. "
        "The correct_index must be between 0 and 3. "
        "Ensure the correct answer is factually accurate."
    )

    return result

def run_quiz(topic):

    result = make_quiz(topic)

    score = 0
    total = 0

    print("\n===== STUDYBUDDY QUIZ =====")
    print("Topic:", result.topic)

    for i, question in enumerate(result.questions, start=1):

        # Validate the question
        if len(question.options) != 4:
            print("Invalid options. Skipping question.")
            continue

        if not 0 <= question.correct_index <= 3:
            print("Invalid answer index. Skipping question.")
            continue

        total += 1

        print(f"\nQ{i}. {question.question}")

        for index, option in enumerate(question.options):
            print(f"{index}. {option}")

        # Get user's answer
        while True:
            try:
                answer = int(input("Your answer (0-3): "))

                if 0 <= answer <= 3:
                    break

                print("Please enter 0, 1, 2 or 3.")

            except ValueError:
                print("Please enter a valid number.")

        # Check answer
        if answer == question.correct_index:
            print("Correct!")
            score += 1
        else:
            print("Incorrect!")
            print(
                "Correct answer:",
                question.options[question.correct_index]
            )
            
# Day 8 - Document Summarisation

def summarise_chain():
    prompt = ChatPromptTemplate.from_template(
        """
        Summarise the following study notes for a college student.

        Give:
        1. A short introduction.
        2. Important concepts.
        3. Key points for revision.
        4. Simple explanations.

        Keep the summary clear and beginner-friendly.

        Notes:
        {text}
        """
    )

    return prompt | get_llm() | StrOutputParser()


    print("\n===== FINAL RESULT =====")
    print(f"Your score: {score}/{total}")

