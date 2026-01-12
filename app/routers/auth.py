"""
Authentication routes for user registration and login.
"""
from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.user import UserCreate, UserResponse, Token
from app.services import auth_service

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    """
    Register a new user.
    
    - **email**: Valid email address
    - **password**: Password (minimum 6 characters)
    
    Returns the created user (without password).
    """
    user = auth_service.register_user(db, user_data)
    return user


@router.post("/login", response_model=Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    Login with email and password to receive an access token.
    
    - **username**: User email (OAuth2 uses 'username' field)
    - **password**: User password
    
    Returns a JWT access token for authenticated requests.
    """
    # OAuth2PasswordRequestForm uses 'username' field, but we treat it as email
    user = auth_service.authenticate_user(db, form_data.username, form_data.password)
    token = auth_service.create_user_token(user)
    return token
