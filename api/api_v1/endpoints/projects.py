# app/api/api_v1/endpoints/projects.py
from fastapi import APIRouter, Depends, Query, status, Response
from app.services.project_service import ProjectService
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectResponse
from app.schemas.common import StandardResponse, PaginatedResponse
from app.api.deps import get_project_service

router = APIRouter()

@router.post("/", response_model=StandardResponse[ProjectResponse], status_code=status.HTTP_201_CREATED)
def create_project(
    project_data: ProjectCreate,
    service: ProjectService = Depends(get_project_service)
):
    project = service.create_project(project_data)
    return StandardResponse(data=project)

@router.get("/{project_id}", response_model=StandardResponse[ProjectResponse])
def get_project(
    project_id: int,
    service: ProjectService = Depends(get_project_service)
):
    project = service.get_project(project_id)
    return StandardResponse(data=project)

@router.get("/", response_model=StandardResponse[PaginatedResponse[ProjectResponse]])
def list_projects(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    service: ProjectService = Depends(get_project_service)
):
    paginated_data = service.get_all_projects(page=page, page_size=page_size)
    response_data = PaginatedResponse[ProjectResponse](**paginated_data)
    return StandardResponse(data=response_data)

@router.put("/{project_id}", response_model=StandardResponse[ProjectResponse])
def update_project(
    project_id: int,
    project_data: ProjectUpdate,
    service: ProjectService = Depends(get_project_service)
):
    project = service.update_project(project_id, project_data)
    return StandardResponse(data=project)

@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(
    project_id: int,
    service: ProjectService = Depends(get_project_service)
):
    service.delete_project(project_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)