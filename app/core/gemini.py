from google import genai
from app.core.config import settings


class GeminiClient:
    _client = None

    @classmethod
    def get_client(cls):
        if cls._client is None:
            cls._client = genai.Client(
                api_key=settings.GOOGLE_API_KEY
            )
        return cls._client