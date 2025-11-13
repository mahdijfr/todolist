import os
from dotenv import load_dotenv

load_dotenv()

# Database settings
DATABASE_URL = os.getenv("DATABASE_URL")

# Business rules settings
MAX_PROJECTS = os.getenv("MAX_PROJECTS")
MAX_TASKS_PER_PROJECT = os.getenv("MAX_TASKS_PER_PROJECT")
