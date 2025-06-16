from .openai_provider import OpenAI
from .base import AIProvider

def get_ai_provider(provider_name: str = "gemini") -> AIProvider:
    if provider_name == "openai":
        return OpenAI()
    raise ValueError(f"Unsupported provider: {provider_name}")
