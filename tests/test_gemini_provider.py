from unittest import TestCase
from unittest.mock import MagicMock, patch

from pydantic import BaseModel

from app.ai.providers.gemini import GeminiProvider


class SampleResponse(BaseModel):
    message: str


class TestGeminiProvider(TestCase):

    @patch("app.ai.providers.gemini.genai.Client")
    @patch("app.ai.providers.gemini.load_dotenv")
    @patch.dict("os.environ", {
        "GEMINI_API_KEY": "fake-api-key",
        "GEMINI_MODEL": "test-model"
    })
    def setUp(self, mock_load_dotenv, mock_client):

        self.mock_client = mock_client.return_value
        self.provider = GeminiProvider()

    def test_generate_text(self):
        self.mock_client.models.generate_content.return_value = MagicMock(
            text="Hello!"
        )

        result = self.provider.generate_text("Say hello")

        self.assertEqual(result, "Hello!")

    def test_generate_structured(self):
        self.mock_client.models.generate_content.return_value = MagicMock(
            parsed={"message": "Hello!"}
        )

        result = self.provider.generate_structured(
            prompt="Generate a response",
            schema=SampleResponse
        )

        self.assertEqual(result.message, "Hello!")
        self.assertIsInstance(result, SampleResponse)