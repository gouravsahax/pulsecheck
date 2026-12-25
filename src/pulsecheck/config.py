from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    api_key: str = "dev-secret-key"
    request_timeout: float = 3.0
    max_retries: int = 3
    sse_interval_sec: float = 2.0
    probes_file: str = "probes.jsonl"


@lru_cache
def get_settings() -> Settings:
    return Settings()