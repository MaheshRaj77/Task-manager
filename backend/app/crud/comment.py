"""
Comment CRUD operations
"""
from app.db.mongodb import get_db
from app.models.models import CommentModel
from typing import Optional, List


async def create_comment(
    task_id: str, user_id: str, text: str
) -> Optional[CommentModel]:
    """Create a new comment"""
    db = get_db()
    
    comment_model = CommentModel(
        task_id=task_id,
        user_id=user_id,
        text=text,
    )
    
    result = await db.comments.insert_one(comment_model.to_dict())
    comment_model.id = result.inserted_id
    return comment_model


async def get_comment(comment_id: str) -> Optional[CommentModel]:
    """Get a comment by ID"""
    db = get_db()
    comment_data = await db.comments.find_one({"_id": comment_id})
    return CommentModel.from_dict(comment_data) if comment_data else None


async def get_task_comments(task_id: str) -> List[CommentModel]:
    """Get all comments for a task"""
    db = get_db()
    comments = await db.comments.find({"task_id": task_id}).to_list(None)
    return [CommentModel.from_dict(c) for c in comments]


async def update_comment(comment_id: str, text: str) -> Optional[CommentModel]:
    """Update a comment"""
    db = get_db()
    
    await db.comments.update_one({"_id": comment_id}, {"$set": {"text": text}})
    return await get_comment(comment_id)


async def delete_comment(comment_id: str) -> bool:
    """Delete a comment"""
    db = get_db()
    result = await db.comments.delete_one({"_id": comment_id})
    return result.deleted_count > 0
