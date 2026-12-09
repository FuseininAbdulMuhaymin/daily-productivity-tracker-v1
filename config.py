
# from pydantic_settings import BaseSettings, SettingsConfigDict


# class Settings(BaseSettings):

#     # Google OAuth configuration
#     google_client: str
#     google_client_secret: str
#     google_redirect_uri: str

#     # JWT configuration
#     jwt_secret_key: str
#     jwt_algorithm: str = "HS256"
#     jwt_expire_minutes: int = 60

#     # Database configuration
#     database_url: str

#     model_config = SettingsConfigDict(
#         env_file=".env",
#         env_file_encoding="utf-8",
#         extra="ignore"
#     )


# settings = Settings()



from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Google OAuth configuration
    # Must match the `google_client_id` key in .env and Google SSO usage.
    google_client_id: str
    google_client_secret: str
    google_redirect_uri: str

    # JWT configuration
    jwt_secret_key: str
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60

    # Database configuration
    database_url: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()
