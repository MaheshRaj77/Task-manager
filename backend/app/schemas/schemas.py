"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class UserCreate(BaseModel):
    """User registration schema"""
    email: EmailStr
    name: str = Field(..., min_length=1, max_length=100)
    password: str = Field(..., min_length=8, max_length=100)


class UserLogin(BaseModel):
    """User login schema"""
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """User response schema"""
    id: str = Field(alias="_id")
    email: str
    name: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        populate_by_name = True


class TokenResponse(BaseModel):
    """Token response schema"""
    access_token: str
    token_type: str = "bearer"


class AuthResponse(BaseModel):
    """Authentication response with user and token"""
    user: UserResponse
    access_token: str
    token_type: str = "bearer"


class ProjectCreate(BaseModel):
    """Project creation schema"""
    name: str = Field(..., min_length=1, max_length=200)
    description: str = Field(default="", max_length=500)


class ProjectUpdate(BaseModel):
    """Project update schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=500)


class ProjectResponse(BaseModel):
    """Project response schema"""
    id: str = Field(alias="_id")
    name: str
    description: str
    user_id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        populate_by_name = True


class TaskCreate(BaseModel):
    """Task creation schema"""
    title: str = Field(..., min_length=1, max_length=200)
    description: str = Field(default="", max_length=1000)
    priority: str = Field(default="medium")  # low, medium, high
    assigned_to: Optional[str] = None


class TaskUpdate(BaseModel):
    """Task update schema"""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    status: Optional[str] = None  # todo, in_progress, done
    priority: Optional[str] = None  # low, medium, high
    assigned_to: Optional[str] = None


class TaskResponse(BaseModel):
    """Task response schema"""
    id: str = Field(alias="_id")
    project_id: str
    title: str
    description: str
    status: str
    priority: str
    assigned_to: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        populate_by_name = True


class CommentCreate(BaseModel):
    """Comment creation schema"""
    text: str = Field(..., min_length=1, max_length=1000)


class CommentUpdate(BaseModel):
    """Comment update schema"""
    text: str = Field(..., min_length=1, max_length=1000)


class CommentResponse(BaseModel):
    """Comment response schema"""
    id: str = Field(alias="_id")
    task_id: str
    user_id: str
    text: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        populate_by_name = True


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    message: str
