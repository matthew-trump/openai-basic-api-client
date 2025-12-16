from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field


class Settings(BaseSettings):
    """Application configuration loaded from environment or .env."""

    openai_api_key: str = Field(...)
    openai_base_url: str | None = Field(default=None)
    default_model: str = Field(default="gpt-4o-mini")

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False)


settings = Settings()
