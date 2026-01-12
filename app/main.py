"""
FastAPI Backend Demo - Main Application Entry Point

A professional backend demo showcasing:
- Clean architecture with separation of concerns
- JWT authentication
- PostgreSQL integration with SQLAlchemy
- RESTful API design
- Docker containerization
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.routers import auth, users, tasks
from app.core.config import settings

# Import models to ensure they are registered with SQLAlchemy
from app.models import user, task

# Create database tables on startup
Base.metadata.create_all(bind=engine)

# Initialize FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="A professional backend demo project built with FastAPI and PostgreSQL",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS middleware
# In production, replace with specific origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(tasks.router)


@app.get("/")
def root():
    """
    Root endpoint - Health check and welcome message.
    """
    return {
        "message": "Welcome to FastAPI Backend Demo",
        "version": settings.APP_VERSION,
        "docs": "/docs",
        "status": "running"
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint for monitoring.
    """
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
