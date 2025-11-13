# app/main.py (This is a new file)
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.api.api_v1.api import api_router
from app.core.config import settings
from app.exceptions.base import ServiceException
from app.schemas.common import ErrorDetail, ErrorResponse

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# --- Custom Exception Handler ---
@app.exception_handler(ServiceException)
async def service_exception_handler(request: Request, exc: ServiceException):
    """ Catches custom ServiceExceptions and formats them. """
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            error=ErrorDetail(code=exc.status_code, message=exc.message)
        ).model_dump(),
    )

# --- Generic 404 Handler ---
@app.exception_handler(404)
async def custom_404_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=404,
        content=ErrorResponse(
            error=ErrorDetail(code=404, message="Resource not found")
        ).model_dump(),
    )

# --- Include the API V1 router ---
app.include_router(api_router, prefix=settings.API_V1_STR)

@app.get("/", tags=["Root"])
def read_root():
    """ Simple health check endpoint. """
    return {"message": f"Welcome to {settings.PROJECT_NAME}"}