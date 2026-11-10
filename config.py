from pydantic_settings import BaseSettings,SettingsConfigDict
from security import jwt


class Settings(BaseSettings):
    google_client:str
    google_client_secret:str
    google_redirect_uri :str
    
    
    jwt_secret_key:str
    jwt_algorithm:str = "HS256"
    jwt_expire_minute: int = 60
    
    
    database_url = str = "database_url"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()


