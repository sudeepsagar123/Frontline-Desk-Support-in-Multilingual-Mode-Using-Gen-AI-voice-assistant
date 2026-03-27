"""
Configuration management for the application
"""

from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "Frontline Desk Support - Voice Assistant"
    APP_VERSION: str = "1.0.0"
    ENV: str = os.getenv("ENV", "development")
    DEBUG: bool = ENV == "development"
    
    # Server
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", 5000))
    
    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://user:password@localhost/voice_assistant"
    )
    
    # Redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    
    # API Keys
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GOOGLE_CLOUD_KEY: str = os.getenv("GOOGLE_CLOUD_KEY", "")
    DEEPGRAM_API_KEY: str = os.getenv("DEEPGRAM_API_KEY", "")
    AZURE_SPEECH_KEY: str = os.getenv("AZURE_SPEECH_KEY", "")
    AZURE_SPEECH_REGION: str = os.getenv("AZURE_SPEECH_REGION", "")
    
    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:3001"]
    
    # JWT
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Features
    ENABLE_SPEECH_RECOGNITION: bool = True
    ENABLE_SPEECH_SYNTHESIS: bool = True
    ENABLE_NLP_PROCESSING: bool = True
    ENABLE_MULTILINGUAL: bool = True
    
    # Supported Languages
    SUPPORTED_LANGUAGES: List[str] = [
        "en",    # English
        "es",    # Spanish
        "fr",    # French
        "de",    # German
        "zh",    # Mandarin Chinese
        "hi",    # Hindi
        "ar",    # Arabic
        "pt",    # Portuguese
        "ja",    # Japanese
        "ru",    # Russian
    ]
    
    # Speech Settings
    SPEECH_RECOGNITION_MODEL: str = "whisper-1"
    SPEECH_RECOGNITION_PROVIDER: str = os.getenv("SPEECH_PROVIDER", "openai")  # openai, google, deepgram, azure
    SPEECH_SYNTHESIS_PROVIDER: str = os.getenv("TTS_PROVIDER", "openai")  # openai, google, azure
    
    # NLP Settings
    NLP_MODEL: str = "gpt-4"  # or gpt-3.5-turbo
    INTENT_THRESHOLD: float = 0.7
    SENTIMENT_THRESHOLD: float = 0.5
    
    # Performance
    REQUEST_TIMEOUT: int = 30
    MAX_UPLOAD_SIZE: int = 25 * 1024 * 1024  # 25MB
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_PERIOD: int = 60  # seconds
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    # Monitoring
    ENABLE_METRICS: bool = True
    METRICS_PORT: int = 8001
    
    class Config:
        env_file = ".env"
        case_sensitive = True

# Create settings instance
settings = Settings()
