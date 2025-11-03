"""
Task endpoints
"""
from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.schemas import TaskCreate, TaskUpdate, TaskResponse
from app.crud.task import (
    create_task,
    get_task,
    get_project_tasks,
    update_task,
    delete_task,
)
from app.crud.project import get_project
from app.api.v1.endpoints.auth import get_current_user
from app.schemas.schemas import UserResponse
from typing import List

router = APIRouter(prefix="/projects", tags=["tasks"])


@router.post("/{project_id}/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_new_task(
    project_id: str,
    task_data: TaskCreate,
    current_user: UserResponse = Depends(get_current_user),
) -> dict:
    """Create a new task in a project"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to create tasks in this project",
        )
    
    task = await create_task(
        project_id=project_id,
        title=task_data.title,
        description=task_data.description,
        priority=task_data.priority,
        assigned_to=task_data.assigned_to,
    )
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to create task",
        )
    
    return {
        "id": task.id,
        "project_id": task.project_id,
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority,
        "assigned_to": task.assigned_to,
        "created_at": task.created_at,
        "updated_at": task.updated_at,
    }


@router.get("/{project_id}/tasks", response_model=List[TaskResponse])
async def list_project_tasks(
    project_id: str,
    current_user: UserResponse = Depends(get_current_user),
) -> List[dict]:
    """Get all tasks for a project"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view tasks in this project",
        )
    
    tasks = await get_project_tasks(project_id)
    
    return [
        {
            "id": t.id,
            "project_id": t.project_id,
            "title": t.title,
            "description": t.description,
            "status": t.status,
            "priority": t.priority,
            "assigned_to": t.assigned_to,
            "created_at": t.created_at,
            "updated_at": t.updated_at,
        }
        for t in tasks
    ]


@router.get("/{project_id}/tasks/{task_id}", response_model=TaskResponse)
async def get_task_detail(
    project_id: str,
    task_id: str,
    current_user: UserResponse = Depends(get_current_user),
) -> dict:
    """Get task details"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view this task",
        )
    
    task = await get_task(task_id)
    
    if not task or task.project_id != project_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    
    return {
        "id": task.id,
        "project_id": task.project_id,
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority,
        "assigned_to": task.assigned_to,
        "created_at": task.created_at,
        "updated_at": task.updated_at,
    }


@router.put("/{project_id}/tasks/{task_id}", response_model=TaskResponse)
async def update_task_detail(
    project_id: str,
    task_id: str,
    task_data: TaskUpdate,
    current_user: UserResponse = Depends(get_current_user),
) -> dict:
    """Update task details"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this task",
        )
    
    task = await get_task(task_id)
    
    if not task or task.project_id != project_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    
    updated_task = await update_task(
        task_id=task_id,
        title=task_data.title,
        description=task_data.description,
        status=task_data.status,
        priority=task_data.priority,
        assigned_to=task_data.assigned_to,
    )
    
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to update task",
        )
    
    return {
        "id": updated_task.id,
        "project_id": updated_task.project_id,
        "title": updated_task.title,
        "description": updated_task.description,
        "status": updated_task.status,
        "priority": updated_task.priority,
        "assigned_to": updated_task.assigned_to,
        "created_at": updated_task.created_at,
        "updated_at": updated_task.updated_at,
    }


@router.delete("/{project_id}/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task_detail(
    project_id: str,
    task_id: str,
    current_user: UserResponse = Depends(get_current_user),
) -> None:
    """Delete a task"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this task",
        )
    
    task = await get_task(task_id)
    
    if not task or task.project_id != project_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    
    success = await delete_task(task_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to delete task",
        )
