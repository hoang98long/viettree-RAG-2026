from pydantic_settings import BaseSettings
from functools import lru_cache
class Settings(BaseSettings):
    primary_model: str = ""
    fallback_model: str = ""