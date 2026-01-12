"""
Pydantic schemas for Task-related request/response validation.
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class TaskBase(BaseModel):
    """
    Base schema with common Task fields.
    """
    title: str = Field(..., min_length=1, max_length=200, description="Task title")
    description: Optional[str] = Field(None, description="Task description (optional)")


class TaskCreate(TaskBase):
    """
    Schema for creating a new task.
    No user_id needed - it's automatically set from authenticated user.
    """
    pass


class TaskUpdate(BaseModel):
    """
    Schema for updating an existing task.
    All fields are optional to allow partial updates.
    """
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="Task title")
    description: Optional[str] = Field(None, description="Task description")
    completed: Optional[bool] = Field(None, description="Task completion status")


class TaskResponse(TaskBase):
    """
    Schema for task response.
    Includes all task data except user_id for security.
    """
    id: int
    completed: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True  # Allows converting from ORM models


class TaskWithOwner(TaskResponse):
    """
    Extended task response that includes user_id.
    Use only in admin contexts or when ownership info is needed.
    """
    user_id: int
    
    class Config:
        from_attributes = True
