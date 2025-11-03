"""
MongoDB database connection and utilities
"""
from motor.motor_asyncio import AsyncClient, AsyncDatabase
from .config import settings
from typing import Optional

# Global database instance
_db: Optional[AsyncDatabase] = None
_client: Optional[AsyncClient] = None


async def connect_to_db() -> None:
    """Connect to MongoDB"""
    global _db, _client
    
    try:
        _client = AsyncClient(settings.mongodb_url)
        _db = _client[settings.database_name]
        
        # Verify connection
        await _client.admin.command('ping')
        print("✓ Connected to MongoDB")
    except Exception as e:
        print(f"✗ Failed to connect to MongoDB: {e}")
        raise


async def close_db_connection() -> None:
    """Close MongoDB connection"""
    global _db, _client
    
    if _client:
        _client.close()
        _db = None
        _client = None
        print("✓ Closed MongoDB connection")


def get_db() -> AsyncDatabase:
    """Get database instance"""
    if _db is None:
        raise RuntimeError("Database not initialized. Call connect_to_db() first.")
    return _db
