from app.agent.prompts import SYSTEM_PROMPT, CURRICULUM_INSTRUCTION
from app.agent.lesson import Lesson
from app.ai.provider import AIProvider
from app.ai.providers.gemini import GeminiProvider


class DutchTutor:

    def __init__(
            self,
            provider: AIProvider | None = None,
            target_language: str = "Dutch",
            explanation_language: str = "English"
    ):
        self.provider = provider or GeminiProvider()
        self.target_language = target_language
        self.explanation_language = explanation_language

    def send_message(self, message: str) -> str:

        if not message.strip():
            return "Please enter a message."

        return self.provider.generate_text(
            prompt=message,
            system_instruction=SYSTEM_PROMPT
        )

    def generate_lesson(
            self,
            topic_title: str,
            level: str,
            description: str
    ) -> Lesson:
        prompt = f"""
        Create a {self.target_language} language lesson based on this curriculum topic.

        Topic: {topic_title}
        Student level: {level}
        Description: {description}

        Requirements:
        - Follow the specified topic.
        - Explain everything in simple {self.explanation_language}.
        - Include relevant {self.target_language} vocabulary with translations.
        - Include practical example sentences with translations.
        - Create one exercise appropriate for the student's level.
        - Do not introduce unrelated grammar topics.
        """

        return self.provider.generate_structured(
            prompt=prompt,
            schema=Lesson,
            system_instruction=(
                    SYSTEM_PROMPT
                    + "\n"
                    + CURRICULUM_INSTRUCTION
            )
        )
