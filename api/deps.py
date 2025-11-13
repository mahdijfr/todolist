# app/api/deps.py
from fastapi import Depends
from sqlalchemy.orm import Session
from database.database import SessionLocal # <-- Correct path

# Import Interfaces (Abstract)
from app.repositories.project_repository.abstract_project import AbstractProjectRepository
from app.repositories.task_repository.abstract_task import AbstractTaskRepository

# Import Implementations (Concrete)
from app.repositories.project_repository.sqlalchemy_project import SQLAlchemyProjectRepository
from app.repositories.task_repository.sqlalchemy_task import SQLAlchemyTaskRepository

# Import Services
from app.services.project_service import ProjectService
from app.services.task_service import TaskService

# --- Level 1: DB Session ---
def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Level 2: Repositories ---
def get_project_repository(db: Session = Depends(get_db)) -> AbstractProjectRepository:
    return SQLAlchemyProjectRepository(db=db)

def get_task_repository(db: Session = Depends(get_db)) -> AbstractTaskRepository:
    return SQLAlchemyTaskRepository(db=db)

# --- Level 3: Services ---
def get_project_service(
    repo: AbstractProjectRepository = Depends(get_project_repository)
) -> ProjectService:
    return ProjectService(repository=repo)

def get_task_service(
    task_repo: AbstractTaskRepository = Depends(get_task_repository),
    project_repo: AbstractProjectRepository = Depends(get_project_repository)
) -> TaskService:
    return TaskService(task_repo=task_repo, project_repo=project_repo)