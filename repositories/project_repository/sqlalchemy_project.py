# app/repositories/project_repository/sqlalchemyproject.py
from sqlalchemy.orm import Session
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate
from app.repositories.project_repository.abstractproject import AbstractProjectRepository # <-- Assumed name
from typing import List, Optional

class SQLAlchemyProjectRepository(AbstractProjectRepository):
    
    def __init__(self, db: Session):
        """ Inject the database session. """
        self.db = db

    def get_by_id(self, project_id: int) -> Optional[Project]:
        return self.db.query(Project).filter(Project.id == project_id).first()

    def get_by_name(self, name: str) -> Optional[Project]:
        return self.db.query(Project).filter(Project.name == name).first()

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Project]:
        return self.db.query(Project).order_by(Project.id).offset(skip).limit(limit).all()
    
    def get_count(self) -> int:
        return self.db.query(Project).count()

    def create(self, project_data: ProjectCreate) -> Project:
        db_project = Project(**project_data.model_dump())
        self.db.add(db_project)
        self.db.commit()
        self.db.refresh(db_project)
        return db_project

    def update(self, db_project: Project, project_data: ProjectUpdate) -> Project:
        update_data = project_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_project, key, value)
        self.db.commit()
        self.db.refresh(db_project)
        return db_project

    def delete(self, db_project: Project) -> Project:
        self.db.delete(db_project)
        self.db.commit()
        return db_project