from .base import AIProvider
from .gemini_provider import GeminiProvider
from .openai_provider import OpenAIProvider

__all__ = ["AIProvider", "OpenAIProvider", "GeminiProvider", "get_provider"]


def get_provider(provider_name: str, api_key: str) -> AIProvider:
    """Factory function to get the appropriate AI provider.

    Args:
        provider_name: One of 'openai' or 'gemini'.
        api_key: API key for the selected provider.

    Returns:
        An AIProvider instance.

    Raises:
        ValueError: If provider_name is not supported.
    """
    providers: dict[str, type[AIProvider]] = {
        "openai": OpenAIProvider,
        "gemini": GeminiProvider,
    }
    if provider_name not in providers:
        raise ValueError(
            f"Unsupported provider: '{provider_name}'. "
            f"Choose one of: {', '.join(providers)}."
        )
    return providers[provider_name](api_key)
