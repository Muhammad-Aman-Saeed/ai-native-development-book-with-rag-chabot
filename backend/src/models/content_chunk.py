from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime


class ContentChunkBase(BaseModel):
    content_id: str
    chunk_text: str
    chunk_metadata: Optional[Dict[str, Any]] = {}
    char_start: int
    char_end: int
    token_count: int


class ContentChunkCreate(ContentChunkBase):
    pass


class ContentChunkUpdate(BaseModel):
    chunk_text: Optional[str] = None
    chunk_metadata: Optional[Dict[str, Any]] = None


class ContentChunk(ContentChunkBase):
    id: str
    created_at: datetime
    updated_at: datetime
    similarity_score: Optional[float] = None

    class Config:
        from_attributes = True