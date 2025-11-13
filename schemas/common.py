from pydantic import BaseModel, Field
from typing import Generic, TypeVar, List, Optional

T = TypeVar('T')

class StandardResponse(BaseModel, Generic[T]):
    """ Standard success response format. """
    status: str = "success"
    data: Optional[T] = None

class PaginatedResponse(BaseModel, Generic[T]):
    """ Standard format for paginated data. """
    page: int
    page_size: int
    total_items: int
    items: List[T]

class ErrorDetail(BaseModel):
    code: int
    message: str

class ErrorResponse(BaseModel):
    status: str = "failure"
    error: ErrorDetail