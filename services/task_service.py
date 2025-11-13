# app/services/task_service.py
# THESE IMPORTS ARE NOW CORRECT
from app.repositories.task_repository.abstract_task import AbstractTaskRepository
from app.repositories.project_repository.abstract_project import AbstractProjectRepository
from app.schemas.task import TaskCreate, TaskUpdate
from app.models.task import Task
from app.core.config import settings
from app.exceptions import service_exceptions as exc
from typing import List, Dict, Any

class TaskService:
    
    def __init__(
        self, 
        task_repo: AbstractTaskRepository, 
        project_repo: AbstractProjectRepository
    ):
        self.task_repo = task_repo
        self.project_repo = project_repo

    # ... (all other methods are the same as my previous response) ...
    def get_task(self, task_id: int) -> Task:
        task = self.task_repo.get_by_id(task_id)
        if not task:
            raise exc.TaskNotFound()
        return task

    def get_tasks_for_project(self, project_id: int, page: int, page_size: int) -> Dict[str, Any]:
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
        if not self.project_repo.get_by_id(project_id):
            raise exc.ProjectNotFound()
            
        if self.task_repo.get_count_for_project(project_id) >= settings.MAX_TASKS_PER_PROJECT:
            raise exc.TaskLimitReached()
            
        return self.task_repo.create(project_id, task_data)

    def update_task(self, task_id: int, task_data: TaskUpdate) -> Task:
        db_task = self.get_task(task_id)
        return self.task_repo.update(db_task, task_data)

    def delete_task(self, task_id: int):
        db_task = self.get_task(task_id)
        self.task_repo.delete(db_task)