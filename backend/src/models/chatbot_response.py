from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class ChatbotResponseBase(BaseModel):
    query_id: str
    response_text: str
    source_chunks: List[str] = []
    confidence_score: float = 0.0
    feedback_status: str = "none"  # positive, negative, neutral, none
    response_metadata: Optional[Dict[str, Any]] = {}


class ChatbotResponseCreate(ChatbotResponseBase):
    pass


class ChatbotResponseUpdate(BaseModel):
    response_text: Optional[str] = None
    confidence_score: Optional[float] = None
    feedback_status: Optional[str] = None


class ChatbotResponse(ChatbotResponseBase):
    id: str
    timestamp: datetime

    class Config:
        from_attributes = True