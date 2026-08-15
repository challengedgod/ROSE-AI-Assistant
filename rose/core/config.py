from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from typing import Optional


class Settings(BaseSettings):
    # App
    app_name: str = "ROSE AI Assistant"
    app_version: str = "0.1.0"
    debug: bool = False

    # API Keys
    openai_api_key: str = Field(default="test-key")
    openai_org_id: Optional[str] = None

    # Models
    reasoning_model: str = "gpt-4o"
    fast_model: str = "gpt-4o-mini"
    coding_model: str = "gpt-4o"
    vision_model: str = "gpt-4o"
    embedding_model: str = "text-embedding-3-small"
    verification_model: str = "gpt-4o"

    # Database
    database_url: str = "******localhost:5432/rose"
    redis_url: str = "redis://localhost:6379"

    # Qdrant
    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "rose_memory"

    # Security
    secret_key: str = Field(default="test-secret")
    access_token_expire_minutes: int = 30

    # Research APIs
    semantic_scholar_api_key: Optional[str] = None

    # Voice
    voice_enabled: bool = False

    # Permissions
    require_approval_for: list[str] = ["delete_file", "run_program", "send_email", "financial_action"]

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
