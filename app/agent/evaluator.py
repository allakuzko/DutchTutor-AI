
import os
from typing import Literal

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel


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

    def __init__(self):
        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.5-flash-lite"
        )

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing!")

        self.client = genai.Client(api_key=api_key)

    def evaluate(
        self,
        answer: str,
        exercise: str
    ) -> EvaluationResult:

        if not answer.strip():
            raise ValueError("Answer cannot be empty!")

        response = self.client.models.generate_content(
            model=self.model,
            contents=f"""
            Exercise:
            {exercise}

            Student's answer:
            {answer}
            """,
            config=types.GenerateContentConfig(
                system_instruction=EVALUATOR_PROMPT,
                response_mime_type="application/json",
                response_schema=EvaluationResult,
                temperature=0.1
            )
        )

        if response.parsed is None:
            raise ValueError(
                "Gemini returned an empty evaluation."
            )

        return EvaluationResult.model_validate(response.parsed)
