import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel

from app.ai.provider import AIProvider, T


class GeminiProvider:

    def __init__(self):
        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing!")

        self.model = os.getenv(
            "GEMINI_MODEL",
            "gemini-3.5-flash-lite"
        )

        self.client = genai.Client(api_key=api_key)

    def generate_text(
        self,
        prompt: str,
        system_instruction: str | None = None
    ) -> str:

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction
            )
        )

        if response.text is None:
            raise ValueError("Gemini returned an empty response.")

        return response.text

    def generate_structured(
        self,
        prompt: str,
        schema: type[T],
        system_instruction: str | None = None
    ) -> T:

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
                response_schema=schema
            )
        )

        if response.parsed is None:
            raise ValueError("Gemini returned an empty structured response.")

        return schema.model_validate(response.parsed)