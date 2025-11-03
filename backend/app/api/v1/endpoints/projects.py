"""
Project endpoints
"""
from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.schemas import ProjectCreate, ProjectUpdate, ProjectResponse
from app.crud.project import (
    create_project,
    get_project,
    get_user_projects,
    update_project,
    delete_project,
)
from app.api.v1.endpoints.auth import get_current_user
from app.schemas.schemas import UserResponse
from typing import List

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_new_project(
    project_data: ProjectCreate,
    current_user: UserResponse = Depends(get_current_user),
) -> dict:
    """Create a new project"""
    project = await create_project(
        name=project_data.name,
        description=project_data.description,
        user_id=current_user.id,
    )
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to create project",
        )
    
    return {
        "id": project.id,
        "name": project.name,
        "description": project.description,
        "user_id": project.user_id,
        "created_at": project.created_at,
        "updated_at": project.updated_at,
    }


@router.get("", response_model=List[ProjectResponse])
async def list_user_projects(
    current_user: UserResponse = Depends(get_current_user),
) -> List[dict]:
    """Get all projects for current user"""
    projects = await get_user_projects(current_user.id)
    
    return [
        {
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "user_id": p.user_id,
            "created_at": p.created_at,
            "updated_at": p.updated_at,
        }
        for p in projects
    ]


@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project_detail(
    project_id: str,
    current_user: UserResponse = Depends(get_current_user),
) -> dict:
    """Get project details"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this project",
        )
    
    return {
        "id": project.id,
        "name": project.name,
        "description": project.description,
        "user_id": project.user_id,
        "created_at": project.created_at,
        "updated_at": project.updated_at,
    }


@router.put("/{project_id}", response_model=ProjectResponse)
async def update_project_detail(
    project_id: str,
    project_data: ProjectUpdate,
    current_user: UserResponse = Depends(get_current_user),
) -> dict:
    """Update project details"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this project",
        )
    
    updated_project = await update_project(
        project_id=project_id,
        name=project_data.name,
        description=project_data.description,
    )
    
    if not updated_project:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to update project",
        )
    
    return {
        "id": updated_project.id,
        "name": updated_project.name,
        "description": updated_project.description,
        "user_id": updated_project.user_id,
        "created_at": updated_project.created_at,
        "updated_at": updated_project.updated_at,
    }


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project_detail(
    project_id: str,
    current_user: UserResponse = Depends(get_current_user),
) -> None:
    """Delete a project"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this project",
        )
    
    success = await delete_project(project_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to delete project",
        )
