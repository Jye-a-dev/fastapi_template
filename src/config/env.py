from functools import lru_cache
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings validated fail-fast from environment variables and .env."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    APP_NAME: str = "FastAPI Template"
    APP_VERSION: str = "0.1.0"
    PORT: int = Field(default=3000, ge=1, le=65535)
    APP_ENV: Literal["development", "staging", "production", "test"] = "development"
    APP_URL: str = "http://localhost:3000"
    API_PREFIX: str = "/api"
    SWAGGER_PATH: str = "/docs"
    CORS_ORIGIN: str = "*"
    RATE_LIMIT_REQUESTS: int = Field(default=100, ge=1)
    RATE_LIMIT_WINDOW_SECONDS: int = Field(default=60, ge=1)
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"

    @field_validator("API_PREFIX", "SWAGGER_PATH")
    @classmethod
    def ensure_leading_slash(cls, value: str) -> str:
        """Ensure URL path prefixes start with a single leading slash and no trailing slash."""
        cleaned = value.strip()
        if not cleaned.startswith("/"):
            cleaned = f"/{cleaned}"
        return cleaned.rstrip("/") or "/"

    @property
    def cors_origins_list(self) -> list[str]:
        """Parse comma-separated CORS_ORIGIN into a list of origins."""
        if self.CORS_ORIGIN.strip() == "*":
            return ["*"]
        return [origin.strip() for origin in self.CORS_ORIGIN.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    """Return cached validated settings instance (fail-fast on invalid env)."""
    return Settings()


settings: Settings = get_settings()
