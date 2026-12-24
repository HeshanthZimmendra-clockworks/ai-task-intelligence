# Backend production CORS review

Inspected backend auth routes, Google verification, settings, middleware, Docker/Compose, source differences, and loaded public settings on 2026-12-21.

The backend allowed ai-task-intelligence.vercel.app but was missing the actual ai-task-intelligence-alpha.vercel.app origin. The alpha origin was appended to source defaults, .env.example, and the existing local .env CORS_ORIGINS line. Existing origins and all other environment settings were preserved. The real .env is not reproduced because it contains backend secrets.

Verified through direct ASGI OPTIONS requests to /api/v1/auth/google: localhost:5173, localhost:3000, ai-task-intelligence.vercel.app, and ai-task-intelligence-alpha.vercel.app each return 200 with their exact Access-Control-Allow-Origin; untrusted.example returns 400 without an allow-origin header. Backend and frontend public Google client IDs match. No database connection, data change, or migration was used.

Live Render still returns HTTP 400 Disallowed CORS origin for the alpha frontend. The local files are corrected, but cloud deployment/environment updates remain necessary. A Render CORS_ORIGINS environment value overrides source defaults; append the alpha domain there, then redeploy/restart the service. The Vercel latest-source redeploy and Google authorized-origin configuration from PRODUCTION_SIGN_IN.md are still needed.

## D:\ai-task-intelligence\ai-task-intelligence\backend\app\core\config.py

````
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


settings = Settings()

````

## D:\ai-task-intelligence\ai-task-intelligence\backend\.env.example

````
APP_NAME="AI Task Intelligence API"
ENVIRONMENT=development
DEBUG=false
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ai_task_intelligence
DB_USER=postgres
DB_PASSWORD=replace-with-database-password
DB_SSLMODE=require
GOOGLE_CLIENT_ID=replace-with-google-web-client-id.apps.googleusercontent.com
JWT_SECRET_KEY=replace-with-a-random-secret-of-at-least-32-characters
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=60
CORS_ORIGINS=["http://localhost:5173","http://localhost:3000","https://ai-task-intelligence.vercel.app","https://ai-task-intelligence-alpha.vercel.app"]
LOG_LEVEL=INFO

````
