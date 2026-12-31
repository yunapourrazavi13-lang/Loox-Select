from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    app_name: str = "LOOX SELECT API"
    environment: str = "development"
    secret_key: str = "dev-only-change-this-secret-before-deployment"
    database_url: str = "sqlite:///./loox.db"
    access_token_minutes: int = 60
    cors_origins: str = "http://localhost:5173"
    demo_mode: bool = True
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
settings = Settings()
