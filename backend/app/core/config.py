from typing import Literal
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "AI Task Intelligence API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    ENVIRONMENT: Literal["development", "test", "production"] = "development"
    DB_HOST: str
    DB_PORT: int = Field(default=5432, ge=1, le=65535)
    DB_NAME: str
    DB_USER: str
    DB_PASSWORD: str
    DB_SSLMODE: str = "require"
    GOOGLE_CLIENT_ID: str = Field(min_length=1)
    JWT_SECRET_KEY: str = Field(min_length=32)
    JWT_ALGORITHM: Literal["HS256"] = "HS256"
    JWT_ACCESS_TOKEN_EXPIRE_MINUTES: int = Field(default=60, ge=1, le=1440)
    CORS_ORIGINS: list[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "https://ai-task-intelligence.vercel.app",
        "https://ai-task-intelligence-alpha.vercel.app",
    ]
    LOG_LEVEL: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    @field_validator("CORS_ORIGINS")
    @classmethod
    def explicit_origins(cls, values):
        if any(value == "*" or not value.startswith(("http://", "https://")) for value in values):
            raise ValueError("CORS requires explicit HTTP(S) origins")
        return values

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=True)

    # Provider selection
    AI_DEFAULT_PROVIDER: Literal["groq", "openai"] = "groq"

    # Groq credentials and ordered model lists
    GROQ_API_KEY: str = ""
    GROQ_DEFAULT_MODELS: list[str] = Field(default_factory=list)
    GROQ_CLASSIFICATION_MODELS: list[str] = Field(default_factory=list)
    GROQ_PLANNING_MODELS: list[str] = Field(default_factory=list)
    GROQ_BLOCKER_ANALYSIS_MODELS: list[str] = Field(default_factory=list)

    # OpenAI credentials and ordered model list
    AI_OPENAI_ENABLED: bool = False
    OPENAI_API_KEY: str = ""
    OPENAI_MODELS: list[str] = Field(default_factory=list)

    # Execution limits
    AI_TIMEOUT_SECONDS: int = Field(default=60, ge=1, le=300)
    AI_MODEL_TIMEOUT_SECONDS: int = Field(default=20, ge=1, le=120)
    AI_MAX_MODEL_ATTEMPTS: int = Field(default=3, ge=1, le=10)
    AI_MAX_CONCURRENT_CALLS: int = Field(default=3, ge=1, le=20)
    AI_MAX_OUTPUT_TOKENS: int = Field(default=1200, ge=1, le=16000)

settings = Settings()
