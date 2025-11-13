# app/services/project_service.py
from app.repositories.project_repository.abstractproject import AbstractProjectRepository # <-- Import the INTERFACE
from app.schemas.project import ProjectCreate, ProjectUpdate
from app.models.project import Project
from app.core.config import settings
from app.exceptions import service_exceptions as exc
from typing import List, Dict, Any

class ProjectService:
    def __init__(self, repository: AbstractProjectRepository): # <-- Depend on the INTERFACE
        """ Inject the ProjectRepository (Interface). """
        self.repository = repository

    def get_project(self, project_id: int) -> Project:
        project = self.repository.get_by_id(project_id)
        if not project:
            raise exc.ProjectNotFound()
        return project

    def get_all_projects(self, page: int, page_size: int) -> Dict[str, Any]:
        skip = (page - 1) * page_size
        limit = page_size
        projects = self.repository.get_all(skip=skip, limit=limit)
        total_count = self.repository.get_count()
        return {
            "items": projects,
            "total_items": total_count,
            "page": page,
            "page_size": page_size
        }

    def create_project(self, project_data: ProjectCreate) -> Project:
        if self.repository.get_by_name(project_data.name):
            raise exc.ProjectAlreadyExists()
        if self.repository.get_count() >= settings.MAX_PROJECTS:
            raise exc.ProjectLimitReached()
        return self.repository.create(project_data)

    def update_project(self, project_id: int, project_data: ProjectUpdate) -> Project:
        db_project = self.get_project(project_id)
        if project_data.name and project_data.name != db_project.name:
            if self.repository.get_by_name(project_data.name):
                raise exc.ProjectAlreadyExists("Name already taken")
        return self.repository.update(db_project, project_data)

    def delete_project(self, project_id: int):
        db_project = self.get_project(project_id)
        self.repository.delete(db_project)