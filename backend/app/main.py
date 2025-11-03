"""
Main FastAPI application
"""
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from app.db.mongodb import connect_to_db, close_db_connection
from app.core.config import settings
from app.core.websocket import manager
from app.api.v1.endpoints import auth, projects, tasks, comments
from app.schemas.schemas import HealthResponse

# Lifespan context manager for startup/shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage app startup and shutdown"""
    # Startup
    await connect_to_db()
    print("✓ Application started")
    yield
    # Shutdown
    await close_db_connection()
    print("✓ Application shutdown")


# Create FastAPI app
app = FastAPI(
    title="Task Manager API",
    description="Collaborative task management platform API",
    version="1.0.0",
    lifespan=lifespan,
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url, "http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix=settings.api_prefix)
app.include_router(projects.router, prefix=settings.api_prefix)
app.include_router(tasks.router, prefix=settings.api_prefix)
app.include_router(comments.router, prefix=settings.api_prefix)


# Health check endpoint
@app.get("/health", response_model=HealthResponse)
async def health_check() -> dict:
    """Health check endpoint"""
    return {"status": "healthy", "message": "API is running"}


# WebSocket endpoint for real-time updates
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket) -> None:
    """WebSocket endpoint for real-time updates"""
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_json()
            # Broadcast received message to all connected clients
            await manager.broadcast(data)
    except WebSocketDisconnect:
        await manager.disconnect(websocket)
    except Exception as e:
        await manager.disconnect(websocket)
        print(f"WebSocket error: {e}")


# Error handler
@app.exception_handler(Exception)
async def general_exception_handler(request, exc: Exception) -> JSONResponse:
    """Handle general exceptions"""
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
    )
