from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    api_title: str = "Issue Tracker API"
    api_version: str = "0.1.0"
    debug: bool = False
    database_url: str = "postgresql://user:password@localhost/issue_tracker"
    secret_key: str = "your-secret-key-change-this-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
