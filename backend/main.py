from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.health import router as health_router
from src.api.content import router as content_router
from src.api.chat import router as chat_router
from src.api.hardware import router as hardware_router
from src.api.assessment import router as assessment_router
from src.config.settings import settings
from src.middleware.cors import add_cors_middleware
from src.middleware.performance import add_performance_middleware
import uvicorn
import os

def create_app():
    """Create and configure the FastAPI application"""
    app = FastAPI(
        title=settings.app_name,
        description="Backend API for AI-native Textbook with RAG chatbot",
        version=settings.app_version,
    )

    # Add performance monitoring middleware first
    add_performance_middleware(app)

    # Add CORS middleware
    add_cors_middleware(app)

    # Import database models to ensure they're registered
    from src.models.database import Base, engine

    # Create database tables
    Base.metadata.create_all(bind=engine)

    # Include API routes
    app.include_router(health_router, prefix="/api/v1", tags=["health"])
    app.include_router(content_router, prefix="/api/v1/content", tags=["content"])
    app.include_router(chat_router, prefix="/api/v1/chat", tags=["chat"])
    app.include_router(hardware_router, prefix="/api/v1/hardware", tags=["hardware"])
    app.include_router(assessment_router, prefix="/api/v1/assessments", tags=["assessments"])

    @app.get("/")
    def read_root():
        return {"message": "AI Textbook RAG Backend API", "version": settings.app_version}

    return app

app = create_app()

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.backend_host,
        port=settings.backend_port,
        reload=True if os.getenv("ENVIRONMENT") != "production" else False
    )