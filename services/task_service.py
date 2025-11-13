from datetime import datetime
from typing import Optional
from core.exceptions import ProjectNotFoundError, TaskLimitExceededError, TaskNotFoundError
from models import Task, TaskStatus
from repositories import TaskRepository, ProjectRepository
from core.config import MAX_TASKS_PER_PROJECT


class TaskService:
    def __init__(self, task_repo: TaskRepository, project_repo: ProjectRepository):
        # This ser vice depends on both repositories.
        self._task_repo = task_repo
        self._project_repo = project_repo

    def add_task_to_project(
            self,
            project_id: int,
            title: str,
            description: Optional[str] = None,
            deadline: Optional[datetime] = None
    ) -> Task:

        # Business Rule 1: The project must exist.
        project = self._project_repo.get_by_id(project_id)
        if not project:
            raise ProjectNotFoundError(project_id)
        # Business Rule 2: Check the task limit for the project.
        if len(self._task_repo.get_all_for_project(project_id)) >= MAX_TASKS_PER_PROJECT:
            raise TaskLimitExceededError(project.name, MAX_TASKS_PER_PROJECT)


        # If rules pass, create the new task object.
        new_task = Task(
            title = title,
            description = description,
            deadline = deadline,
            project_id = project_id
        )

        # Delegate saving to the repository.
        return self._task_repo.add(new_task)

    def get_task_by_id(self, task_id: int) -> Task:
        task = self._task_repo.get_by_id(task_id)
        if not task:
            raise TaskNotFoundError(task_id)
        return task

    def get_task_by_name(self, task_name: str) -> Task:
        task = self._task_repo.get_by_name(task_name)
        if not task:
            raise TaskNotFoundError(task_name)
        return task

    def change_task_status(self, task_id: int, new_status: TaskStatus) -> Task:
        task_to_update = self.get_task_by_id(task_id)
        # Business Rule: You could add rules here, e.g., a 'DONE' task cannot be moved back to 'TO DO'
        # For now, we keep it simple.

        task_to_update.status = new_status

        # Business Logic: If a task is marked as done, set its completion time.
        if new_status == TaskStatus.DONE and task_to_update.closed_at is None:
            task_to_update.closed_at = datetime.utcnow()
        elif new_status != TaskStatus.DONE:
            task_to_update.closed_at = None

        return self._task_repo.update(task_to_update)
