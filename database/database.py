# database/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings  # <-- Import the new 'settings' object

# Use the DATABASE_URL from the new settings object
engine = create_engine(settings.DATABASE_URL)

# This SessionLocal is what FastAPI will use to create sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, expire_on_commit=False, bind=engine)