from fastapi.middleware.cors import CORSMiddleware
from typing import List
from src.config.settings import settings

def add_cors_middleware(app):
    """Add CORS middleware to the FastAPI application"""
    # Determine allowed origins based on environment
    if settings.frontend_url and settings.frontend_url != "*":
        allowed_origins = [settings.frontend_url]
    else:
        allowed_origins = ["*"]

    # Add common development origins
    if settings.debug:
        allowed_origins.extend([
            "http://localhost:3000",
            "http://localhost:3001",
            "http://127.0.0.1:3000",
            "http://127.0.0.1:3001",
            "http://localhost:3000:*",  # Allow any port for local development
            "http://127.0.0.1:*"
        ])

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        # Expose custom headers if needed
        # expose_headers=["Access-Control-Allow-Origin"]
    )