from pathlib import Path
from typing import List

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Local AI Workbench"
    debug: bool = True
    api_prefix: str = "/api/v1"
    jwt_secret_key: str = "change-me"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 720
    database_url: str = "sqlite:///./local_ai_workbench.db"
    redis_url: str = "redis://localhost:6379/0"
    allow_origins: List[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]
    qwen_model_name: str = "Qwen/Qwen2.5-1.5B-Instruct"
    embedding_model_name: str = "BAAI/bge-small-zh-v1.5"
    model_device: str = "cpu"
    token_bucket_capacity: int = 20
    token_bucket_refill_rate: float = 0.5
    upload_dir: str = "uploads"
    vector_dir: str = "chroma"
    gui_cache_dir: str = "gui_cache"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @field_validator("allow_origins", mode="before")
    @classmethod
    def split_origins(cls, value):
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

    @property
    def upload_path(self) -> Path:
        path = Path(self.upload_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path

    @property
    def vector_path(self) -> Path:
        path = Path(self.vector_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path


settings = Settings()
