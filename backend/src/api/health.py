from fastapi import APIRouter
from pydantic import BaseModel
from datetime import datetime
import os

router = APIRouter()

class HealthResponse(BaseModel):
    status: str
    timestamp: str
    version: str
    dependencies: dict

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint to verify the service is running"""
    # Check dependencies
    dependencies_status = {
        "qdrant": "unknown",
        "database": "unknown"
    }
    
    # Note: In a real implementation, you'd check actual connectivity
    # For now, we'll just return basic status
    
    return HealthResponse(
        status="healthy",
        timestamp=datetime.utcnow().isoformat(),
        version=os.getenv("APP_VERSION", "0.1.0"),
        dependencies=dependencies_status
    )