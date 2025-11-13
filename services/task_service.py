from app.repositories.task_repository.abstracttask import AbstractTaskRepository
from app.repositories.project_repository.abstractproject import AbstractProjectRepository
from app.schemas.task import TaskCreate, TaskUpdate
from app.models.task import Task
from app.core.config import settings # <-- Use new settings object
from app.exceptions import service_exceptions as exc
from typing import List, Dict, Any

class TaskService:
    
    def __init__(
        self, 
        task_repo: AbstractTaskRepository, 
        project_repo: AbstractProjectRepository
    ):
        """
        Inject the Task and Project repositories (Interfaces).
        """
        self.task_repo = task_repo
        self.project_repo = project_repo

    def get_task(self, task_id: int) -> Task:
        """
        Get a single task by its ID, raising 404 if not found.
        """
        task = self.task_repo.get_by_id(task_id)
        if not task:
            raise exc.TaskNotFound()
        return task

    def get_tasks_for_project(self, project_id: int, page: int, page_size: int) -> Dict[str, Any]:
        """
        Get a paginated list of tasks for a specific project.
        """
        # Rule 1: Check if the project exists
        if not self.project_repo.get_by_id(project_id):
            raise exc.ProjectNotFound()
            
        skip = (page - 1) * page_size
        limit = page_size
        
        tasks = self.task_repo.get_by_project_id(project_id, skip=skip, limit=limit)
        total_count = self.task_repo.get_count_for_project(project_id)
        
        return {
            "items": tasks,
            "total_items": total_count,
            "page": page,
            "page_size": page_size
        }

    def create_task(self, project_id: int, task_data: TaskCreate) -> Task:
        """
        Create a new task for a project, checking business rules.
        """
        # Rule 1: Project must exist
        if not self.project_repo.get_by_id(project_id):
            raise exc.ProjectNotFound()
            
        # Rule 2: Check task limit for the project
        if self.task_repo.get_count_for_project(project_id) >= settings.MAX_TASKS_PER_PROJECT:
            raise exc.TaskLimitReached()
            
        # Pass project_id and data to the repository's create method
        return self.task_repo.create(project_id, task_data)

    def update_task(self, task_id: int, task_data: TaskUpdate) -> Task:
        """
        Update an existing task.
        """
        # Rule 1: Task must exist
        db_task = self.get_task(task_id) # Uses the 404-checked method
            
        # (Add any other task-specific update rules here if needed)
            
        return self.task_repo.update(db_task, task_data)

    def delete_task(self, task_id: int):
        """
        Delete an existing task.
        """
        db_task = self.get_task(task_id) # Uses the 404-checked method
        self.task_repo.delete(db_task)
        # No return value needed for a 204 response