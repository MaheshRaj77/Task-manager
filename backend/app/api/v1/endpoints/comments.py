"""
Comment endpoints
"""
from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.schemas import CommentCreate, CommentUpdate, CommentResponse
from app.crud.comment import (
    create_comment,
    get_comment,
    get_task_comments,
    update_comment,
    delete_comment,
)
from app.crud.task import get_task
from app.crud.project import get_project
from app.api.v1.endpoints.auth import get_current_user
from app.schemas.schemas import UserResponse
from typing import List

router = APIRouter(prefix="/projects", tags=["comments"])


@router.post(
    "/{project_id}/tasks/{task_id}/comments",
    response_model=CommentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_new_comment(
    project_id: str,
    task_id: str,
    comment_data: CommentCreate,
    current_user: UserResponse = Depends(get_current_user),
) -> dict:
    """Create a new comment on a task"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to comment on this project",
        )
    
    task = await get_task(task_id)
    
    if not task or task.project_id != project_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    
    comment = await create_comment(
        task_id=task_id,
        user_id=current_user.id,
        text=comment_data.text,
    )
    
    if not comment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to create comment",
        )
    
    return {
        "id": comment.id,
        "task_id": comment.task_id,
        "user_id": comment.user_id,
        "text": comment.text,
        "created_at": comment.created_at,
        "updated_at": comment.updated_at,
    }


@router.get("/{project_id}/tasks/{task_id}/comments", response_model=List[CommentResponse])
async def list_task_comments(
    project_id: str,
    task_id: str,
    current_user: UserResponse = Depends(get_current_user),
) -> List[dict]:
    """Get all comments for a task"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to view comments on this project",
        )
    
    task = await get_task(task_id)
    
    if not task or task.project_id != project_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    
    comments = await get_task_comments(task_id)
    
    return [
        {
            "id": c.id,
            "task_id": c.task_id,
            "user_id": c.user_id,
            "text": c.text,
            "created_at": c.created_at,
            "updated_at": c.updated_at,
        }
        for c in comments
    ]


@router.put("/{project_id}/tasks/{task_id}/comments/{comment_id}", response_model=CommentResponse)
async def update_comment_detail(
    project_id: str,
    task_id: str,
    comment_id: str,
    comment_data: CommentUpdate,
    current_user: UserResponse = Depends(get_current_user),
) -> dict:
    """Update a comment"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update comments on this project",
        )
    
    task = await get_task(task_id)
    
    if not task or task.project_id != project_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    
    comment = await get_comment(comment_id)
    
    if not comment or comment.task_id != task_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found",
        )
    
    if comment.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Can only edit your own comments",
        )
    
    updated_comment = await update_comment(comment_id, comment_data.text)
    
    if not updated_comment:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to update comment",
        )
    
    return {
        "id": updated_comment.id,
        "task_id": updated_comment.task_id,
        "user_id": updated_comment.user_id,
        "text": updated_comment.text,
        "created_at": updated_comment.created_at,
        "updated_at": updated_comment.updated_at,
    }


@router.delete("/{project_id}/tasks/{task_id}/comments/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_comment_detail(
    project_id: str,
    task_id: str,
    comment_id: str,
    current_user: UserResponse = Depends(get_current_user),
) -> None:
    """Delete a comment"""
    project = await get_project(project_id)
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found",
        )
    
    if project.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete comments on this project",
        )
    
    task = await get_task(task_id)
    
    if not task or task.project_id != project_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    
    comment = await get_comment(comment_id)
    
    if not comment or comment.task_id != task_id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found",
        )
    
    if comment.user_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Can only delete your own comments",
        )
    
    success = await delete_comment(comment_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to delete comment",
        )
