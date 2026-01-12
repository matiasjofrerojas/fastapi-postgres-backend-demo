"""
User routes for accessing user information.
"""
from fastapi import APIRouter, Depends
from app.schemas.user import UserResponse
from app.models.user import User
from app.core.security import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/me", response_model=UserResponse)
def get_current_user_info(
    current_user: User = Depends(get_current_user)
):
    """
    Get current authenticated user information.
    
    Requires a valid JWT token in the Authorization header.
    
    Returns the current user's profile data.
    """
    return current_user
