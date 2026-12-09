from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from app.auth.config import AuthJWTSettings
from app.infra.redis.config import RedisSettings
# pyarch:settings-imports


class DatabaseSettings(BaseSettings):
    """Read from DATABASE_* variables, e.g. DATABASE_URL."""

    url: str

    model_config = SettingsConfigDict(
        env_prefix="DATABASE_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


def load_database_settings() -> DatabaseSettings:
    # The URL comes from the environment, not from constructor arguments.
    return DatabaseSettings()  # type: ignore[call-arg]


class PaginationSettings(BaseModel):
    default_limit: int = 50
    max_limit: int = 100


class Settings(BaseSettings):
    database: DatabaseSettings = Field(default_factory=load_database_settings)
    pagination: PaginationSettings = PaginationSettings()
    auth_jwt: AuthJWTSettings = AuthJWTSettings()
    redis: RedisSettings = RedisSettings()
    # pyarch:settings-fields

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        extra="ignore",
    )


settings = Settings()
