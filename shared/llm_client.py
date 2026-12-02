"""Thin OpenAI-compatible client used across modules."""

from openai import OpenAI

from shared.config import get_settings


def get_openai_client() -> OpenAI:
    settings = get_settings()
    if not settings.openai_api_key:
        raise RuntimeError(
            "缺少 OPENAI_API_KEY。请复制 .env.example 为 .env 并填入密钥。"
        )
    return OpenAI(
        api_key=settings.openai_api_key,
        base_url=settings.openai_base_url,
    )


def chat(messages: list[dict], **kwargs) -> str:
    """One-shot chat completion; returns assistant text."""
    settings = get_settings()
    client = get_openai_client()
    response = client.chat.completions.create(
        model=kwargs.pop("model", settings.openai_model),
        messages=messages,
        **kwargs,
    )
    return response.choices[0].message.content or ""
