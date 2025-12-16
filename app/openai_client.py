from openai import OpenAI

from .config import settings


def get_openai_client() -> OpenAI:
    """Construct an OpenAI client using configured API key/base URL."""

    kwargs: dict[str, str] = {"api_key": settings.openai_api_key}
    if settings.openai_base_url:
        kwargs["base_url"] = settings.openai_base_url
    return OpenAI(**kwargs)
