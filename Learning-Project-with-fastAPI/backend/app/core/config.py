from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# Points to Learning-Project-with-fastAPI/backend/
BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        extra="ignore",
    )

    DB_CONNECTION: str
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    CORS_ORIGINS: str = "http://localhost:5174,http://localhost:3000,http://127.0.0.1:5174,http://127.0.0.1:3000"

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",") if origin.strip()]

    @property
    def UPLOAD_DIR(self) -> Path:
        return BASE_DIR / "uploads"


settings = Settings()
