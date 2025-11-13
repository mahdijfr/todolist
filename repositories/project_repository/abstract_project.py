from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate

class AbstractProjectRepository(ABC):

    @abstractmethod
    def get_by_id(self, project_id: int) -> Optional[Project]:
        """Get a project by its ID."""
        raise NotImplementedError

    @abstractmethod
    def get_by_name(self, name: str) -> Optional[Project]:
        """Get a project by its name."""
        raise NotImplementedError

    @abstractmethod
    def get_all(self, skip: int = 0, limit: int = 100) -> List[Project]:
        """Get all projects with pagination."""
        raise NotImplementedError

    @abstractmethod
    def get_count(self) -> int:
        """Get the total count of projects."""
        raise NotImplementedError

    @abstractmethod
    def create(self, project_data: ProjectCreate) -> Project:
        """Create a new project."""
        raise NotImplementedError

    @abstractmethod
    def update(self, db_project: Project, project_data: ProjectUpdate) -> Project:
        """Update an existing project."""
        raise NotImplementedError

    @abstractcustomethod
    def delete(self, db_project: Project) -> Project:
        """Delete an existing project."""
        raise NotImplementedError