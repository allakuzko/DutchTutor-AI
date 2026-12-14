from typing import Literal

from pydantic import BaseModel

from app.ai.provider import AIProvider
from app.ai.providers.gemini import GeminiProvider


class EvaluationResult(BaseModel):
    status: Literal[
        "correct",
        "partially_correct",
        "incorrect"
    ]

    original_answer: str
    corrected_answer: str
    explanation: str

    error_type: Literal[
        "none",
        "grammar",
        "spelling",
        "vocabulary",
        "word_order",
        "multiple"
    ]

    encouragement: str
    should_repeat: bool


EVALUATOR_PROMPT = """
You are an expert Dutch language evaluator.

Evaluate the student's Dutch answer.

The student is a beginner (A0-A1).
All explanations must be in English.

RULES:
- Check grammar, spelling, vocabulary and word order.
- Accept alternative grammatically correct answers.
- Do not penalize stylistic differences.
- Distinguish minor spelling mistakes from grammar errors.
- Provide a corrected version when necessary.
- Explain mistakes in simple English.
- Be friendly and encouraging.
- Never invent errors.

STATUS:
- correct: The answer is linguistically correct.
- partially_correct: The intended meaning is clear,
  but there are some mistakes.
- incorrect: The answer contains significant errors.

REPETITION:
- should_repeat = true when another attempt is useful.
- should_repeat = false when the answer is correct
  or no repetition is necessary.
"""


class AnswerEvaluator:

    def __init__(self, provider: AIProvider | None = None):
        self.provider = provider or GeminiProvider()

    def evaluate(
            self,
            answer: str,
            exercise: str
    ) -> EvaluationResult:
        if not answer.strip():
            raise ValueError("Answer cannot be empty!")

        prompt = f"""
        Exercise:
        {exercise}

        Student's answer:
        {answer}
        """

        return self.provider.generate_structured(
            prompt=prompt,
            schema=EvaluationResult,
            system_instruction=EVALUATOR_PROMPT
        )
