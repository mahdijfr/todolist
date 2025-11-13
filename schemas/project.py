# app/schemas/project.py
from pydantic import BaseModel, Field
from typing import Optional

NAME_MAX_LEN = 100
DESC_MAX_LEN = 500

class ProjectBase(BaseModel):
    name: str = Field(..., max_length=NAME_MAX_LEN)
    description: Optional[str] = Field(None, max_length=DESC_MAX_LEN)

class ProjectCreate(ProjectBase):
    """ Schema for POST request body. """
    pass

class ProjectUpdate(BaseModel):
    """ Schema for PUT request body (all optional). """
    name: Optional[str] = Field(None, max_length=NAME_MAX_LEN)
    description: Optional[str] = Field(None, max_length=DESC_MAX_LEN)

class ProjectResponse(ProjectBase):
    """ Schema for GET response. """
    id: int
    class Config:
        from_attributes = True