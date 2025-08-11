import os

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    name_db: str = os.getenv("POSTGRES_DB")
    password_db: str = os.getenv("POSTGRES_PASSWORD")
    host: str = os.getenv("DATABASE_HOST")
