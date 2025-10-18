"""Application configuration using pydantic-settings"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str

    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080  # 7 days

    # App
    API_V1_PREFIX: str = "/api/v1"
    DEBUG: bool = False
    DEMO_MODE: bool = False

    # CORS
    ALLOWED_ORIGINS: str = "http://localhost:8081"

    # Optional integrations
    OPENAI_API_KEY: str | None = None
    WOLT_PARTNER_API_KEY: str | None = None
    TENBIS_API_KEY: str | None = None

    @property
    def allowed_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",")]

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
