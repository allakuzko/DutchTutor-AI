
from pydantic import BaseModel, Field


class VocabularyItem(BaseModel):
    dutch: str = Field(description="Dutch word or expression")
    english: str = Field(description="English translation")


class ExampleSentence(BaseModel):
    dutch: str = Field(description="Example sentence in Dutch")
    english: str = Field(description="English translation")


class Lesson(BaseModel):
    topic: str = Field(description="Title of the lesson")
    level: str = Field(description="Student's language level")
    explanation: str = Field(description="Grammar and topic explanation in English")

    vocabulary: list[VocabularyItem] = Field(
        description="New Dutch vocabulary with English translations"
    )

    examples: list[ExampleSentence] = Field(
        description="Practical Dutch sentences with English translations"
    )

    exercise: str = Field(
        description="An exercise for the student to complete"
    )
