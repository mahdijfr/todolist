from typing import Optional

from core.exceptions import ProjectLimitExceededError, DuplicateProjectNameError, ProjectNotFoundError
from models import Project
from repositories import ProjectRepository
from core.config import MAX_PROJECTS


class ProjectService:
    # contains the business logic for project-related operations
    def __init__(self, project_repo: ProjectRepository):
        self._repo = project_repo

    def create_project(self, name: str, description: Optional[str] = None) -> Project:
        # creates a new project after validating business rules.
        # Business Rule 1: Check if the total number of projects exceeds the limit.
        if len(self._repo.get_all()) >= MAX_PROJECTS:
            raise ProjectLimitExceededError(MAX_PROJECTS)

        # Business Rule 2: Ensure the project name is unique.
        if self._repo.get_by_name(name):
            raise DuplicateProjectNameError(name)

        # If rules pass, create the new model object.
        new_project = Project(name = name, description = description)

        # Delegate the actual saving to the repository.
        return self._repo.add(new_project)

    def get_project_by_id(self, project_id: int) -> Project:
        project = self._repo.get_by_id(project_id)
        if not project:
            raise ProjectNotFoundError(project_id)
        return project

    def get_project_by_name(self, project_name: str) -> Project:
        project = self._repo.get_by_name(project_name)
        if not project:
            raise ProjectNotFoundError(project_name)
        return project

    def get_all_projects(self) -> list[Project]:

        return self._repo.get_all()

    def update_project(self, project_id: int, name: str, description: str) -> Project:
        project_to_update = self.get_project_by_id(project_id)

        # Business Rule: Check for name duplication only if the name is being changed.
        if project_to_update.name != name and self._repo.get_by_name(name):
            raise DuplicateProjectNameError(name)

        project_to_update.name = name
        project_to_update.description = description
        return self._repo.update(project_to_update)

    def delete_project_by_id(self, project_id: int) -> None:
        # Business Rule: Ensure the project exists before attempting to delete.
        self.get_project_by_id(project_id)
        self._repo.delete(project_id)
