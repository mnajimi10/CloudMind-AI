
from functools import lru_cache
from typing import Literal

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    APP_NAME: str = "CloudMind AI"
    APP_VERSION: str = "1.0.0"

    ENVIRONMENT: Literal[
        "development",
        "testing",
        "production",
    ] = "development"

    DEBUG: bool = True

    DB_HOST: str = "localhost"
    DB_PORT: int = Field(default=5432, ge=1, le=65535)
    DB_NAME: str = "cloudmind"
    DB_USER: str = "cloudmind_user"
    DB_PASSWORD: str = ""

    DB_SSL_MODE: Literal["disable", "verify-full"] = "disable"
    DB_SSL_CA_FILE: str | None = None

    KEY_VAULT_URL: str | None = None
    DB_PASSWORD_SECRET_NAME: str = "postgres-password"

    API_V1_PREFIX: str = "/api/v1"

    @model_validator(mode="after")
    def validate_environment(self):
        if self.ENVIRONMENT == "production":
            if self.DEBUG:
                raise ValueError("DEBUG must be false in production.")

            if not self.KEY_VAULT_URL:
                raise ValueError("KEY_VAULT_URL is required in production.")

            if self.DB_SSL_MODE != "verify-full":
                raise ValueError(
                    "DB_SSL_MODE must be verify-full in production."
                )

        return self


@lru_cache
def get_settings() -> Settings:
    return Settings()
