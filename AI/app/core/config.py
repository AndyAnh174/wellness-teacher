from typing import List
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # App Config
    PROJECT_NAME: str = "Wellness Teacher AI Agents"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "your-super-secret-key-change-me"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8 # 8 days

    
    # Database (Postgres)
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int = 5432
    
    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

    # MinIO
    MINIO_ENDPOINT: str
    MINIO_ACCESS_KEY: str
    MINIO_SECRET_KEY: str
    MINIO_BUCKET: str = "wellness-docs"
    MINIO_SECURE: bool = False # False for localhost (http)

    # Redis
    REDIS_HOST: str
    REDIS_PORT: int = 6379
    
    @property
    def REDIS_URL(self) -> str:
        return f"redis://{self.REDIS_HOST}:{self.REDIS_PORT}/0"

    # Qdrant
    QDRANT_HOST: str
    QDRANT_PORT: int = 6333
    
    @property
    def QDRANT_URL(self) -> str:
        return f"http://{self.QDRANT_HOST}:{self.QDRANT_PORT}"

    # Ollama (Embeddings)
    OLLAMA_BASE_URL: str # Remote: http://222.253.80.30:11434
    EMBEDDING_MODEL: str = "bge-m3:567m"
    
    # Ollama (Functions - Local)
    FUNCTION_OLLAMA_URL: str = "http://localhost:11434"
    FUNCTION_MODEL: str = "functiongemma:270m"

    # External Chat API (Gemma/OpenAI Compatible)
    CHAT_API_KEY: str
    CHAT_API_BASE_URL: str = "https://api.groq.com/openai/v1" 
    CHAT_MODEL: str = "gemma3-27b-it"

    model_config = SettingsConfigDict(
        env_file=".env", 
        env_ignore_empty=True,
        extra="ignore"
    )

settings = Settings()
