"""
Business logic for Task operations.
Handles CRUD operations and ensures proper authorization.
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.task import Task
from app.models.user import User
from app.schemas.task import TaskCreate, TaskUpdate


class TaskService:
    """
    Service layer for Task-related business logic.
    """
    
    @staticmethod
    def create_task(db: Session, task_data: TaskCreate, user: User) -> Task:
        """
        Create a new task for the authenticated user.
        
        Args:
            db: Database session
            task_data: Task creation data
            user: Authenticated user
            
        Returns:
            Created task
        """
        task = Task(
            title=task_data.title,
            description=task_data.description,
            user_id=user.id
        )
        
        db.add(task)
        db.commit()
        db.refresh(task)
        
        return task
    
    @staticmethod
    def get_user_tasks(
        db: Session, 
        user: User, 
        skip: int = 0, 
        limit: int = 100,
        completed: Optional[bool] = None
    ) -> List[Task]:
        """
        Get all tasks for the authenticated user with optional filtering.
        
        Args:
            db: Database session
            user: Authenticated user
            skip: Number of records to skip (pagination)
            limit: Maximum number of records to return
            completed: Optional filter by completion status
            
        Returns:
            List of user's tasks
        """
        query = db.query(Task).filter(Task.user_id == user.id)
        
        # Apply optional filter
        if completed is not None:
            query = query.filter(Task.completed == completed)
        
        # Apply pagination and sorting
        tasks = query.order_by(Task.created_at.desc()).offset(skip).limit(limit).all()
        
        return tasks
    
    @staticmethod
    def get_task_by_id(db: Session, task_id: int, user: User) -> Task:
        """
        Get a specific task by ID, ensuring it belongs to the authenticated user.
        
        Args:
            db: Database session
            task_id: Task ID
            user: Authenticated user
            
        Returns:
            Task object
            
        Raises:
            HTTPException: If task not found or doesn't belong to user
        """
        task = db.query(Task).filter(Task.id == task_id).first()
        
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with id {task_id} not found"
            )
        
        # Verify ownership
        if task.user_id != user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to access this task"
            )
        
        return task
    
    @staticmethod
    def update_task(
        db: Session, 
        task_id: int, 
        task_data: TaskUpdate, 
        user: User
    ) -> Task:
        """
        Update a task, ensuring it belongs to the authenticated user.
        
        Args:
            db: Database session
            task_id: Task ID
            task_data: Task update data
            user: Authenticated user
            
        Returns:
            Updated task
            
        Raises:
            HTTPException: If task not found or doesn't belong to user
        """
        # Get task and verify ownership
        task = TaskService.get_task_by_id(db, task_id, user)
        
        # Update only provided fields
        update_data = task_data.model_dump(exclude_unset=True)
        
        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fields to update"
            )
        
        for field, value in update_data.items():
            setattr(task, field, value)
        
        db.commit()
        db.refresh(task)
        
        return task
    
    @staticmethod
    def delete_task(db: Session, task_id: int, user: User) -> None:
        """
        Delete a task, ensuring it belongs to the authenticated user.
        
        Args:
            db: Database session
            task_id: Task ID
            user: Authenticated user
            
        Raises:
            HTTPException: If task not found or doesn't belong to user
        """
        # Get task and verify ownership
        task = TaskService.get_task_by_id(db, task_id, user)
        
        db.delete(task)
        db.commit()
    
    @staticmethod
    def get_task_statistics(db: Session, user: User) -> dict:
        """
        Get task statistics for the authenticated user.
        
        Args:
            db: Database session
            user: Authenticated user
            
        Returns:
            Dictionary with task statistics
        """
        total_tasks = db.query(Task).filter(Task.user_id == user.id).count()
        completed_tasks = db.query(Task).filter(
            Task.user_id == user.id, 
            Task.completed == True
        ).count()
        pending_tasks = total_tasks - completed_tasks
        
        return {
            "total": total_tasks,
            "completed": completed_tasks,
            "pending": pending_tasks,
            "completion_rate": round((completed_tasks / total_tasks * 100), 2) if total_tasks > 0 else 0
        }


# Create singleton instance
task_service = TaskService()
