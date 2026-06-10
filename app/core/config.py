import os
from pathlib import Path
from typing import Final
from dotenv import load_dotenv

load_dotenv()
env_path = Path(__file__).parent.parent / ".env"
env_file = os.getenv('ENV_FILE', '.env')


class Settings:
      # DB Configuration
    SECRET_KEY: str = os.getenv("SECRET_KEY", "")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    DB_CONNECTION_STRING: str = os.getenv('DB_CONNECTION_STRING', '')  # This is the connection string for the database