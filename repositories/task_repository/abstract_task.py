from abc import ABC, abstractmethod
from typing import Optional, List

from models import Task


class TaskRepository(ABC):
# This is the interface for all task-related data operations
    @abstractmethod
    def add(self, task: Task) -> Task:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, task_id: int) -> Optional[Task]:
        raise NotImplementedError

    @abstractmethod
    def get_by_name(self, task_name: str) -> Optional[Task]:
        raise NotImplementedError

    @abstractmethod
    def get_all_for_project(self, project_id: int) -> List[Task]:
    # The list of all tasks for specific project
        raise NotImplementedError

    @abstractmethod
    def update(self, task: Task) -> Task:
        raise NotImplementedError

    @abstractmethod
    def delete(self, task_id: int) -> None:
        raise NotImplementedError
