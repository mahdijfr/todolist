# app/repositories/project_repository/abstract_project.py
from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate

class AbstractProjectRepository(ABC):

    @abstractmethod
    def get_by_id(self, project_id: int) -> Optional[Project]:
        raise NotImplementedError

    @abstractmethod
    def get_by_name(self, name: str) -> Optional[Project]:
        raise NotImplementedError

    @abstractmethod
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Project]:
        raise NotImplementedError

    @abstractmethod
    def get_count(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def create(self, project_data: ProjectCreate) -> Project:
        raise NotImplementedError

    @abstractmethod
    def update(self, db_project: Project, project_data: ProjectUpdate) -> Project:
        raise NotImplementedError

    @abstractmethod
    def delete(self, db_project: Project) -> Project:
        raise NotImplementedError