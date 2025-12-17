"""Configuration for the B2B Data Fusion Engine"""
from pydantic import BaseSettings


class Settings(BaseSettings):
    app_name: str = "B2B Data Fusion Engine"
    debug: bool = True


settings = Settings()
