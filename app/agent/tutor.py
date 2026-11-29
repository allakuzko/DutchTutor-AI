
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from app.agent.prompts import (
    SYSTEM_PROMPT,
    CURRICULUM_INSTRUCTION
)
from app.agent.lesson import Lesson


class DutchTutor:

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

        self.chat = self.client.chats.create(
            model=self.model,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.7
            )
        )

    def send_message(self, message: str) -> str:

        if not message.strip():
            return "Please enter a message."

        response = self.chat.send_message(message)

        return response.text

    def generate_lesson(
        self,
        topic_title: str,
        level: str,
        description: str
    ) -> Lesson:

        response = self.client.models.generate_content(
            model=self.model,

            contents=f"""
            Create a Dutch language lesson based on this curriculum topic.

            Topic: {topic_title}
            Student level: {level}
            Description: {description}

            Requirements:
            - Follow the specified topic.
            - Explain everything in simple English.
            - Include relevant Dutch vocabulary with translations.
            - Include practical example sentences with translations.
            - Create one exercise appropriate for the student's level.
            - Do not introduce unrelated grammar topics.
            """,

            config=types.GenerateContentConfig(
                system_instruction=(
                    SYSTEM_PROMPT
                    + "\n"
                    + CURRICULUM_INSTRUCTION
                ),
                response_mime_type="application/json",
                response_schema=Lesson,
                temperature=0.7
            )
        )

        if response.parsed is None:
            raise ValueError(
                "Gemini returned an empty lesson."
            )

        return Lesson.model_validate(response.parsed)
