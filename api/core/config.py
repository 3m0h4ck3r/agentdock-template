from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "AgentDock API"
    API_V1_STR: str = "/api/v1"
    
    # Security
    SECRET_KEY: str = "agentdock-super-secret-key-change-in-prod"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
    
    # DB
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/agentdock"
    
    # Redis / Celery
    REDIS_URL: str = "redis://localhost:6379/0"

    # AI Providers
    OPENAI_API_KEY: str | None = None
    ANTHROPIC_API_KEY: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()
