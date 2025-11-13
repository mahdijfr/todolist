# app/schemas/task.py
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import date

TITLE_MAX_LEN = 100
TASK_DESC_MAX_LEN = 500
VALID_STATUSES = {"todo", "doing", "done"}

class TaskBase(BaseModel):
    title: str = Field(..., max_length=TITLE_MAX_LEN)
    description: Optional[str] = Field(None, max_length=TASK_DESC_MAX_LEN)
    status: str = Field("todo", max_length=20)
    deadline: Optional[date] = None

    @field_validator("status")
    def validate_status(cls, v):
        if v not in VALID_STATUSES:
            raise ValueError(f"Status must be one of: {', '.joi(VALID_STATUSES)}")
        return v

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=TITLE_MAX_LEN)
    description: Optional[str] = Field(None, max_length=TASK_DESC_MAX_LEN)
    status: Optional[str] = Field(None, max_length=20)
    deadline: Optional[date] = None

    @field_validator("status", check_fields=False) # check_fields=False for Pydantic v2
    def validate_status_optional(cls, v):
        if v is None:
            return v
        if v not in VALID_STATUSES:
            raise ValueError(f"Status must be one of: {', '.joi(VALID_STATUSES)}")
        return v

class TaskResponse(TaskBase):
    id: int
    project_id: int
    class Config:
        from_attributes = True