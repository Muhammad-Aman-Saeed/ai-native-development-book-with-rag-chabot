from fastapi.middleware.cors import CORSMiddleware
from typing import List

def add_cors_middleware(app):
    """Add CORS middleware to the FastAPI application"""
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, specify your frontend domain
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        # Expose custom headers if needed
        # expose_headers=["Access-Control-Allow-Origin"]
    )