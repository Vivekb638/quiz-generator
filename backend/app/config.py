from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    gemini_api_key: str
    max_file_size_mb: int = 500
    upload_dir: str = "uploads"
    whisper_model: str = "small"

    class Config:
        env_file = ".env"

settings = Settings()