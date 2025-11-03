"""
Project CRUD operations
"""
from app.db.mongodb import get_db
from app.models.models import ProjectModel
from typing import Optional, List


async def create_project(
    name: str, description: str, user_id: str
) -> Optional[ProjectModel]:
    """Create a new project"""
    db = get_db()
    
    project_model = ProjectModel(
        name=name,
        description=description,
        user_id=user_id,
    )
    
    result = await db.projects.insert_one(project_model.to_dict())
    project_model.id = result.inserted_id
    return project_model


async def get_project(project_id: str) -> Optional[ProjectModel]:
    """Get a project by ID"""
    db = get_db()
    project_data = await db.projects.find_one({"_id": project_id})
    return ProjectModel.from_dict(project_data) if project_data else None


async def get_user_projects(user_id: str) -> List[ProjectModel]:
    """Get all projects for a user"""
    db = get_db()
    projects = await db.projects.find({"user_id": user_id}).to_list(None)
    return [ProjectModel.from_dict(p) for p in projects]


async def update_project(
    project_id: str, name: Optional[str] = None, description: Optional[str] = None
) -> Optional[ProjectModel]:
    """Update a project"""
    db = get_db()
    
    update_data = {}
    if name is not None:
        update_data["name"] = name
    if description is not None:
        update_data["description"] = description
    
    if not update_data:
        return await get_project(project_id)
    
    await db.projects.update_one({"_id": project_id}, {"$set": update_data})
    return await get_project(project_id)


async def delete_project(project_id: str) -> bool:
    """Delete a project"""
    db = get_db()
    result = await db.projects.delete_one({"_id": project_id})
    return result.deleted_count > 0
