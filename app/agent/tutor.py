import os

from google import genai
from google.genai import types
from dotenv import load_dotenv

from app.agent.prompts import SYSTEM_PROMPT


class DutchTutor:
    def __init__(self, model: str = "gemini-3.5-flash-lite"):
        load_dotenv()

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing!")

        self.client = genai.Client(api_key=api_key)
        self.model = model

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
