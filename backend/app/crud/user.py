"""
User CRUD operations
"""
from app.db.mongodb import get_db
from app.models.models import UserModel
from app.core.security import hash_password
from typing import Optional


async def create_user(email: str, name: str, password: str) -> Optional[UserModel]:
    """Create a new user"""
    db = get_db()
    
    # Check if user already exists
    existing = await db.users.find_one({"email": email})
    if existing:
        return None
    
    user_model = UserModel(
        email=email,
        name=name,
        hashed_password=hash_password(password),
    )
    
    result = await db.users.insert_one(user_model.to_dict())
    user_model.id = result.inserted_id
    return user_model


async def get_user_by_email(email: str) -> Optional[UserModel]:
    """Get user by email"""
    db = get_db()
    user_data = await db.users.find_one({"email": email})
    return UserModel.from_dict(user_data) if user_data else None


async def get_user_by_id(user_id: str) -> Optional[UserModel]:
    """Get user by ID"""
    db = get_db()
    user_data = await db.users.find_one({"_id": user_id})
    return UserModel.from_dict(user_data) if user_data else None
