from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class UserQueryBase(BaseModel):
    session_id: str
    query_text: str
    query_type: str = "general"  # general, selected_text, clarification
    selected_text: Optional[str] = None
    source_page: Optional[str] = None
    user_id: Optional[str] = None


class UserQueryCreate(UserQueryBase):
    pass


class UserQueryUpdate(BaseModel):
    query_text: Optional[str] = None
    selected_text: Optional[str] = None
    source_page: Optional[str] = None


class UserQuery(UserQueryBase):
    id: str
    timestamp: datetime

    class Config:
        from_attributes = True