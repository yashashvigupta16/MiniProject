from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "AlgoMind API"
    APP_VERSION: str = "0.1.0"
    ENABLE_API_DOCS: bool = True

    DATABASE_URL: str
    DB_ECHO: bool = False

    @field_validator("DATABASE_URL", mode="before")
    @classmethod
    def normalize_database_url(cls, value: str) -> str:
        if isinstance(value, str):
            if value.startswith("postgres://"):
                return "postgresql+psycopg://" + value[len("postgres://"):]
            if value.startswith("postgresql://"):
                return "postgresql+psycopg://" + value[len("postgresql://"):]
        return value

    SENTENCE_TRANSFORMER_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    SEMANTIC_BACKEND: str = "local"
    WEIGHT_REQUIRED_SKILLS: float = 0.50
    WEIGHT_SEMANTIC_SIMILARITY: float = 0.30
    WEIGHT_PREFERRED_SKILLS: float = 0.20
    MAX_FILE_SIZE_MB: int = 5
    CORS_ORIGINS: str = "http://localhost:8501,http://127.0.0.1:8501"

    JWT_SECRET_KEY: str = "algomind-local-dev-jwt-secret-key-change-me"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]


settings = Settings()