from pydantic_settings import BaseSettings,SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str
    API_VERSION: str
    ENVIRONMENT: str
    
    MODEL_NAME: str
    MODEL_VERSION: str = "v1"
    NEUTRAL_THRESHOLD: float = 0.55
    
    DATABASE_URL: str
    
    model_config=SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

settings=Settings()