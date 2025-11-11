# src/essay_corrector/openai_config.py
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from openai import OpenAI

class AppSettings(BaseSettings):
    # OpenAI
    openai_api_key: str = Field(default="", validation_alias="OPENAI_API_KEY")
    model_name: str = "gpt-4o-mini"
    temperature: float = 0.2

    # Storage
    results_dir: str = "results"
    corrections_file: str = "corrections.jsonl"
    reviews_file: str = "teacher_reviews.jsonl"

    # .env support
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        protected_namespaces=("settings_",),
    )

settings = AppSettings()
