from functools import lru_cache
from pathlib import Path

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BACKEND_ROOT / ".env", extra="ignore"
    )
    database_url: SecretStr | None = None
    client_ip_header: str | None = None

    @field_validator("database_url")
    @classmethod
    def use_psycopg(cls, value: SecretStr | None) -> SecretStr | None:
        # Hosting providers issue postgres:// or postgresql:// URLs without a driver.
        if value is None:
            return None
        scheme, separator, rest = value.get_secret_value().partition("://")
        if separator and scheme in {"postgres", "postgresql"}:
            return SecretStr("postgresql+psycopg://" + rest)
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
