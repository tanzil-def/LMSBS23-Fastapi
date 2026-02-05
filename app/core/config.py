from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MYSQL_URL: str = "mysql+aiomysql://libraryuser:StrongPassword123@localhost/library"
    SECRET_KEY: str = "your_super_secret_key_here"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    ENV: str = "development"
    DEBUG: bool = True
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
