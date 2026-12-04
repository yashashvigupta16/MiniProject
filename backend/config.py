from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str
    DB_ECHO: bool = False
    SENTENCE_TRANSFORMER_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    WEIGHT_REQUIRED_SKILLS: float = 0.50
    WEIGHT_SEMANTIC_SIMILARITY: float = 0.30
    WEIGHT_PREFERRED_SKILLS: float = 0.20
    MAX_FILE_SIZE_MB: int = 5
    CORS_ORIGINS: str = "http://localhost:8501,http://127.0.0.1:8501"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()