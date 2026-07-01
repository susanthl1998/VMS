from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "IIM Lucknow VMS"
    secret_key: str = "iiml-vms-dev-secret-change-in-production"
    database_url: str = "sqlite:///./vms.db"
    qr_token_expire_hours: int = 48
    session_expire_hours: int = 12

    class Config:
        env_file = ".env"


settings = Settings()
