from pydantic import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    app_env: str = "dev"
    app_base_url: str = "http://localhost:8000"
    tz: str = "Europe/Istanbul"

    database_url: str

    azure_tenant_id: str
    azure_client_id: str
    graph_scopes: str = "Notes.Read User.Read"
    graph_auth_mode: str = "public_client"

    llm_provider: str = "openai"
    openai_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.1"

    smtp_host: str | None = None
    smtp_port: int | None = None
    smtp_user: str | None = None
    smtp_pass: str | None = None
    smtp_from: str | None = None
    teams_webhook_url: str | None = None

    class Config:
        env_file = ".env"
        case_sensitive = False

@lru_cache
def get_settings():
    return Settings()
