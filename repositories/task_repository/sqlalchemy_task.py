from sqlalchemy.orm import Session
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from app.repositories.task_repository.abstracttask import AbstractTaskRepository # Assumed name
from typing import List, Optional

class SQLAlchemyTaskRepository(AbstractTaskRepository):

    def __init__(self, db: Session):
        """
        Inject the database session.
        """
        self.db = db

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a single task by its ID.
        """
        return self.db.query(Task).filter(Task.id == task_id).first()

    def get_by_project_id(self, project_id: int, skip: int = 0, limit: int = 100) -> List[Task]:
        """
        Get all tasks associated with a specific project, with pagination.
        """
        return (
            self.db.query(Task)
            .filter(Task.project_id == project_id)
            .order_by(Task.id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_count_for_project(self, project_id: int) -> int:
        """
        Get the total number of tasks for a specific project.
        """
        return self.db.query(Task).filter(Task.project_id == project_id).count()

    def create(self, project_id: int, task_data: TaskCreate) -> Task:
        """
        Create a new task for a project.
        (Note: We pass project_id separately as it's not in the TaskCreate schema).
        """
        # Convert Pydantic schema to dictionary and add the project_id
        db_task = Task(**task_data.model_dump(), project_id=project_id)
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def update(self, db_task: Task, task_data: TaskUpdate) -> Task:
        """
        Update an existing task.
        """
        # Get data from Pydantic model, excluding unset fields
        update_data = task_data.model_dump(exclude_unset=True)
        
        for key, value in update_data.items():
            setattr(db_task, key, value)
            
        self.db.commit()
        self.db.refresh(db_task)
        return db_task

    def delete(self, db_task: Task) -> Task:
        """
        Delete an existing task.
        """
        self.db.delete(db_task)
        self.db.commit()
        return db_task