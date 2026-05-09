from app.core.types import LOG_LEVEL, ENVIRONMENT

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str = "sqlite:///./test.db"
    log_level: LOG_LEVEL = "INFO"
    max_connections: int = 10
    environment: ENVIRONMENT = "development"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
    )


settings = Settings()
