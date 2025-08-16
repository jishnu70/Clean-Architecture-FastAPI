# src/infrastructure/system_config.py

from pydantic_settings import BaseSettings, SettingsConfigDict

class SystemConfig(BaseSettings):
    DATABASE_URL: str = ""
    SECRET_KEY : str = ""
    JWT_ALGORITHM: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

config = SystemConfig()
def get_config():
    if config is None:
        global config
        config = SystemConfig()
    return config
