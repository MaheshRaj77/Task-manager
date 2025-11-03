"""
Task CRUD operations
"""
from app.db.mongodb import get_db
from app.models.models import TaskModel
from typing import Optional, List


async def create_task(
    project_id: str,
    title: str,
    description: str,
    priority: str = "medium",
    assigned_to: Optional[str] = None,
) -> Optional[TaskModel]:
    """Create a new task"""
    db = get_db()
    
    task_model = TaskModel(
        project_id=project_id,
        title=title,
        description=description,
        priority=priority,
        assigned_to=assigned_to,
    )
    
    result = await db.tasks.insert_one(task_model.to_dict())
    task_model.id = result.inserted_id
    return task_model


async def get_task(task_id: str) -> Optional[TaskModel]:
    """Get a task by ID"""
    db = get_db()
    task_data = await db.tasks.find_one({"_id": task_id})
    return TaskModel.from_dict(task_data) if task_data else None


async def get_project_tasks(project_id: str) -> List[TaskModel]:
    """Get all tasks for a project"""
    db = get_db()
    tasks = await db.tasks.find({"project_id": project_id}).to_list(None)
    return [TaskModel.from_dict(t) for t in tasks]


async def update_task(
    task_id: str,
    title: Optional[str] = None,
    description: Optional[str] = None,
    status: Optional[str] = None,
    priority: Optional[str] = None,
    assigned_to: Optional[str] = None,
) -> Optional[TaskModel]:
    """Update a task"""
    db = get_db()
    
    update_data = {}
    if title is not None:
        update_data["title"] = title
    if description is not None:
        update_data["description"] = description
    if status is not None:
        update_data["status"] = status
    if priority is not None:
        update_data["priority"] = priority
    if assigned_to is not None:
        update_data["assigned_to"] = assigned_to
    
    if not update_data:
        return await get_task(task_id)
    
    await db.tasks.update_one({"_id": task_id}, {"$set": update_data})
    return await get_task(task_id)


async def delete_task(task_id: str) -> bool:
    """Delete a task"""
    db = get_db()
    result = await db.tasks.delete_one({"_id": task_id})
    return result.deleted_count > 0
