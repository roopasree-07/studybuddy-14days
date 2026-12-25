
from pydantic import BaseModel, Field


# One flashcard
class Flashcard(BaseModel):
    question: str = Field(
        description="A short question"
    )

    answer: str = Field(
        description="A one-line answer"
    )


# Collection of flashcards
class FlashcardSet(BaseModel):
    topic: str

    cards: list[Flashcard] = Field(
        description="Exactly five flashcards"
    )


# One quiz question
class QuizQuestion(BaseModel):
    question: str = Field(
        description="A clear quiz question"
    )

    options: list[str] = Field(
        min_length=4,
        max_length=4,
        description="Exactly four answer options"
    )

    correct_index: int = Field(
        ge=0,
        le=3,
        description="Index of correct option, from 0 to 3"
    )


# Collection of quiz questions
class QuizSet(BaseModel):
    topic: str

    questions: list[QuizQuestion] = Field(
        description="Exactly three quiz questions"
    )
