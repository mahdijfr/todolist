from typing import Optional, List

from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Project
from repositories.project_repository.abstract_project import ProjectRepository


class SqlAlchemyProjectRepository(ProjectRepository):
    def __init__(self, session: Session):
        self.session = session

    def add(self, project: Project) -> Project:
        self.session.add(project)
        self.session.flush()
        return project

    def get_by_id(self, project_id: int) -> Optional[Project]:
        return self.session.get(Project, project_id)

    def get_by_name(self, project_name: str) -> Optional[Project]:
        statement = select(Project).filter_by(name=project_name)
        return self.session.scalars(statement).first()

    def get_all(self) -> List[Project]:
        statement = select(Project)
        return list(self.session.scalars(statement).all())

    def update(self, project: Project) -> Project:
        self.session.add(project)
        self.session.flush()
        return project

    def delete(self, project_id: int) -> None:
        project = self.get_by_id(project_id)
        if project:
            self.session.delete(project)
            self.session.flush()
