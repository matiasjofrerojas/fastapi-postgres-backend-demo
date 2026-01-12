"""
Task router - REST API endpoints for task management.
All endpoints require JWT authentication.
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.task import TaskCreate, TaskUpdate, TaskResponse
from app.services.task_service import task_service


router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
    responses={
        401: {"description": "Unauthorized - Invalid or missing token"},
        403: {"description": "Forbidden - Insufficient permissions"}
    }
)


@router.post(
    "",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new task",
    description="Create a new task for the authenticated user. The task is automatically associated with the current user."
)
def create_task(
    task_data: TaskCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Create a new task.
    
    - **title**: Task title (required, 1-200 characters)
    - **description**: Task description (optional)
    
    Returns the created task with auto-generated ID and timestamps.
    """
    task = task_service.create_task(db, task_data, current_user)
    return task


@router.get(
    "",
    response_model=List[TaskResponse],
    summary="Get all user tasks",
    description="Retrieve all tasks belonging to the authenticated user. Supports pagination and filtering."
)
def get_tasks(
    skip: int = 0,
    limit: int = 100,
    completed: Optional[bool] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> List[TaskResponse]:
    """
    Get all tasks for the current user.
    
    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100)
    - **completed**: Filter by completion status (optional)
    
    Returns a list of tasks ordered by creation date (newest first).
    """
    tasks = task_service.get_user_tasks(db, current_user, skip, limit, completed)
    return tasks


@router.get(
    "/stats",
    summary="Get task statistics",
    description="Get statistics about the authenticated user's tasks (total, completed, pending, completion rate)."
)
def get_task_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> dict:
    """
    Get task statistics for the current user.
    
    Returns:
    - **total**: Total number of tasks
    - **completed**: Number of completed tasks
    - **pending**: Number of pending tasks
    - **completion_rate**: Percentage of completed tasks
    """
    stats = task_service.get_task_statistics(db, current_user)
    return stats


@router.get(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Get a specific task",
    description="Retrieve a specific task by ID. Only returns the task if it belongs to the authenticated user.",
    responses={
        404: {"description": "Task not found"},
        403: {"description": "Not authorized to access this task"}
    }
)
def get_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Get a specific task by ID.
    
    - **task_id**: ID of the task to retrieve
    
    Returns the task if it exists and belongs to the current user.
    Raises 404 if not found, 403 if it belongs to another user.
    """
    task = task_service.get_task_by_id(db, task_id, current_user)
    return task


@router.put(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Update a task",
    description="Update an existing task. Only the owner can update their tasks. All fields are optional for partial updates.",
    responses={
        404: {"description": "Task not found"},
        403: {"description": "Not authorized to update this task"}
    }
)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> TaskResponse:
    """
    Update a task.
    
    - **task_id**: ID of the task to update
    - **title**: New task title (optional)
    - **description**: New task description (optional)
    - **completed**: New completion status (optional)
    
    Only provided fields will be updated (partial update supported).
    Returns the updated task.
    """
    task = task_service.update_task(db, task_id, task_data, current_user)
    return task


@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a task",
    description="Delete an existing task. Only the owner can delete their tasks.",
    responses={
        404: {"description": "Task not found"},
        403: {"description": "Not authorized to delete this task"}
    }
)
def delete_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
) -> None:
    """
    Delete a task.
    
    - **task_id**: ID of the task to delete
    
    Permanently deletes the task. This action cannot be undone.
    Returns 204 No Content on success.
    """
    task_service.delete_task(db, task_id, current_user)
