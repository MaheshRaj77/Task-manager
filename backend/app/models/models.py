"""
User data model for MongoDB
"""
from datetime import datetime
from typing import Optional
from bson import ObjectId


class UserModel:
    """User document in MongoDB"""
    
    collection_name = "users"
    
    def __init__(
        self,
        email: str,
        name: str,
        hashed_password: str,
        id: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        self.id = id or str(ObjectId())
        self.email = email
        self.name = name
        self.hashed_password = hashed_password
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
    
    def to_dict(self) -> dict:
        """Convert model to dictionary"""
        return {
            "_id": self.id,
            "email": self.email,
            "name": self.name,
            "hashed_password": self.hashed_password,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
    
    @staticmethod
    def from_dict(data: dict) -> "UserModel":
        """Create model from dictionary"""
        return UserModel(
            email=data.get("email"),
            name=data.get("name"),
            hashed_password=data.get("hashed_password"),
            id=data.get("_id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class ProjectModel:
    """Project document in MongoDB"""
    
    collection_name = "projects"
    
    def __init__(
        self,
        name: str,
        description: str,
        user_id: str,
        id: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        self.id = id or str(ObjectId())
        self.name = name
        self.description = description
        self.user_id = user_id
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
    
    def to_dict(self) -> dict:
        """Convert model to dictionary"""
        return {
            "_id": self.id,
            "name": self.name,
            "description": self.description,
            "user_id": self.user_id,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
    
    @staticmethod
    def from_dict(data: dict) -> "ProjectModel":
        """Create model from dictionary"""
        return ProjectModel(
            name=data.get("name"),
            description=data.get("description"),
            user_id=data.get("user_id"),
            id=data.get("_id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class TaskModel:
    """Task document in MongoDB"""
    
    collection_name = "tasks"
    
    def __init__(
        self,
        project_id: str,
        title: str,
        description: str,
        status: str = "todo",  # todo, in_progress, done
        priority: str = "medium",  # low, medium, high
        assigned_to: Optional[str] = None,
        id: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        self.id = id or str(ObjectId())
        self.project_id = project_id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.assigned_to = assigned_to
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
    
    def to_dict(self) -> dict:
        """Convert model to dictionary"""
        return {
            "_id": self.id,
            "project_id": self.project_id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "assigned_to": self.assigned_to,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
    
    @staticmethod
    def from_dict(data: dict) -> "TaskModel":
        """Create model from dictionary"""
        return TaskModel(
            project_id=data.get("project_id"),
            title=data.get("title"),
            description=data.get("description"),
            status=data.get("status", "todo"),
            priority=data.get("priority", "medium"),
            assigned_to=data.get("assigned_to"),
            id=data.get("_id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )


class CommentModel:
    """Comment document in MongoDB"""
    
    collection_name = "comments"
    
    def __init__(
        self,
        task_id: str,
        user_id: str,
        text: str,
        id: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        self.id = id or str(ObjectId())
        self.task_id = task_id
        self.user_id = user_id
        self.text = text
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
    
    def to_dict(self) -> dict:
        """Convert model to dictionary"""
        return {
            "_id": self.id,
            "task_id": self.task_id,
            "user_id": self.user_id,
            "text": self.text,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
    
    @staticmethod
    def from_dict(data: dict) -> "CommentModel":
        """Create model from dictionary"""
        return CommentModel(
            task_id=data.get("task_id"),
            user_id=data.get("user_id"),
            text=data.get("text"),
            id=data.get("_id"),
            created_at=data.get("created_at"),
            updated_at=data.get("updated_at"),
        )
