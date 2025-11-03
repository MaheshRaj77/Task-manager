"""
WebSocket manager for real-time updates
"""
from typing import Set
from fastapi import WebSocket
import json
from datetime import datetime


class WebSocketManager:
    """Manages WebSocket connections and broadcasts"""
    
    def __init__(self):
        self.active_connections: Set[WebSocket] = set()
    
    async def connect(self, websocket: WebSocket) -> None:
        """Accept and register a new WebSocket connection"""
        await websocket.accept()
        self.active_connections.add(websocket)
    
    async def disconnect(self, websocket: WebSocket) -> None:
        """Remove a WebSocket connection"""
        self.active_connections.discard(websocket)
    
    async def broadcast(self, message: dict) -> None:
        """
        Broadcast a message to all connected clients
        
        Args:
            message: Dictionary to send as JSON
        """
        message["timestamp"] = datetime.utcnow().isoformat()
        
        disconnected = set()
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception:
                # Connection is dead, mark for removal
                disconnected.add(connection)
        
        # Clean up dead connections
        for connection in disconnected:
            await self.disconnect(connection)
    
    async def broadcast_to_project(self, project_id: str, message: dict) -> None:
        """
        Broadcast a message to all clients connected to a specific project
        
        Args:
            project_id: Project ID to target
            message: Dictionary to send
        """
        message["project_id"] = project_id
        await self.broadcast(message)


# Global WebSocket manager instance
manager = WebSocketManager()
