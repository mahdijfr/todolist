# app/api/api_v1/api.py
from fastapi import APIRouter
from app.api.api_v1.endpoints import projects, tasks

api_router = APIRouter()
api_router.include_router(projects.router, prefix="/projects", tags=["Projects"])
api_router.include_router(tasks.router, prefix="/projects", tags=["Project Tasks"])