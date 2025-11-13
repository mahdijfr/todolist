# app/api/api_v1/endpoints/tasks.py
from fastapi import APIRouter, Depends, Query, status, Response
from app.services.task_service import TaskService
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.schemas.common import StandardResponse, PaginatedResponse
from app.api.deps import get_task_service

router = APIRouter()

@router.post("/{project_id}/tasks", response_model=StandardResponse[TaskResponse], status_code=status.HTTP_201_CREATED)
def create_task_for_project(
    project_id: int,
    task_data: TaskCreate,
    service: TaskService = Depends(get_task_service)
):
    task = service.create_task(project_id, task_data)
    return StandardResponse(data=task)

@router.get("/{project_id}/tasks", response_model=StandardResponse[PaginatedResponse[TaskResponse]])
def list_tasks_for_project(
    project_id: int,
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    service: TaskService = Depends(get_task_service)
):
    paginated_data = service.get_tasks_for_project(project_id, page, page_size)
    response_data = PaginatedResponse[TaskResponse](**paginated_data)
    return StandardResponse(data=response_data)

@router.put("/tasks/{task_id}", response_model=StandardResponse[TaskResponse])
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    service: TaskService = Depends(get_task_service)
):
    """
    Update a task's details (title, description, status, or deadline)
    by its unique task ID.
    """
    updated_task = service.update_task(task_id, task_data)
    return StandardResponse(data=updated_task)


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    service: TaskService = Depends(get_task_service)
):
    """
    Delete a task by its unique task ID.
    """
    service.delete_task(task_id)
    # A 204 response has no body, so we return a Response object
    return Response(status_code=status.HTTP_204_NO_CONTENT)