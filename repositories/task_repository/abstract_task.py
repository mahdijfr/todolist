# app/repositories/task_repository/abstract_task.py
from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate

class AbstractTaskRepository(ABC):

    @abstractmethod
    def get_by_id(self, task_id: int) -> Optional[Task]:
        raise NotImplementedError

    @abstractmethod
    def get_by_project_id(self, project_id: int, skip: int = 0, limit: int = 100) -> List[Task]:
        raise NotImplementedError

    @abstractmethod
    def get_count_for_project(self, project_id: int) -> int:
        raise NotImplementedError

    @abstractmethod
    def create(self, project_id: int, task_data: TaskCreate) -> Task:
        raise NotImplementedError

    @abstractmethod
    def update(self, db_task: Task, task_data: TaskUpdate) -> Task:
        raise NotImplementedError

    @abstractmethod
    def delete(self, db_task: Task) -> Task:
        raise NotImplementedError