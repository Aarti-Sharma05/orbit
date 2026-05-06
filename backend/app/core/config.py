from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):

    DATABASE_URL : str 

    SECRET_KEY : str

    REDIS_URL : str

    ACCESS_TOKEN_EXPIRE : int
    REFRESH_TOKEN_EXPIRE : int
    
    SMTP_HOST : str 
    SMTP_PORT : int
    SMTP_PASSWORD : str
    SMTP_USER : str

    class Config:
        env_file = ".env"


@lru_cache
def get_settings():
    return Settings()