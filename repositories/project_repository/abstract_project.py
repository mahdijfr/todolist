from abc import ABC, abstractmethod
from typing import Optional, List

from models import Project


class ProjectRepository(ABC):
# This is the interface for all project-related data operations
    @abstractmethod
    def add(self, project: Project) -> Project:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, project_id: int) -> Optional[Project]:
        raise NotImplementedError

    @abstractmethod
    def get_by_name(self, project_name: str) -> Optional[Project]:
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> List[Project]:
        raise NotImplementedError

    @abstractmethod
    def update(self, project: Project) -> Project:
        raise NotImplementedError

    @abstractmethod
    def delete(self, project_id: int) -> None:
        raise NotImplementedError
