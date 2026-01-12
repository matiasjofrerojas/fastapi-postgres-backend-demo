"""
Pydantic schemas for User-related request/response validation.
"""
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class UserCreate(BaseModel):
    """
    Schema for user registration request.
    """
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=6, description="User password (min 6 characters)")


class UserResponse(BaseModel):
    """
    Schema for user response (excludes sensitive data like password).
    """
    id: int
    email: str
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True  # Allows converting from ORM models


class Token(BaseModel):
    """
    Schema for JWT token response.
    """
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """
    Schema for data extracted from JWT token.
    """
    email: Optional[str] = None
