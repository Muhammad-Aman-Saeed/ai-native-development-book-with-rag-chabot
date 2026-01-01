from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime


class TextbookContentBase(BaseModel):
    title: str
    module: str
    chapter: str
    content: str
    type: str
    content_metadata: Optional[Dict[str, Any]] = {}
    source_path: str
    version: Optional[str] = "1.0.0"


class TextbookContentCreate(TextbookContentBase):
    pass


class TextbookContentUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    content_metadata: Optional[Dict[str, Any]] = None
    version: Optional[str] = None


class TextbookContent(TextbookContentBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True