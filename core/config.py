import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

# Load .env file from the project root
env_path = os.path.join(os.path.dirname(__file__), '..', '..', '.env')
load_dotenv(dotenv_path=env_path)

class Settings(BaseSettings):
    """
    Manages application settings using Pydantic for type validation.
    Reads variables from your .env file.
    """
    
    # --- Database (from Phase 2) ---
    DATABASE_URL: str
    
    # --- Business Logic (from Phase 1 & 2) ---
    # These names match your .env file
    MAX_PROJECTS: int = 100
    MAX_TASKS_PER_PROJECT: int = 1000

    # --- API Settings (for Phase 3) ---
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "ToDoList API"

    class Config:
        case_sensitive = True
        env_file = env_path
        env_file_encoding = 'utf-8'

# Create a single, importable instance for the whole app
settings = Settings()