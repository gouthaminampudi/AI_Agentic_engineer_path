from openai import OpenAI

from app.config import OPENAI_API_KEY


def get_client() -> OpenAI:
    """Build the shared OpenAI client for the app."""
    return OpenAI(api_key=OPENAI_API_KEY)
