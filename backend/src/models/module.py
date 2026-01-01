from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class ModuleBase(BaseModel):
    name: str
    number: int
    description: str
    order: int
    estimated_duration: Optional[str] = None
    learning_objectives: List[str] = []
    prerequisites: List[str] = []


class ModuleCreate(ModuleBase):
    pass


class ModuleUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    estimated_duration: Optional[str] = None
    learning_objectives: Optional[List[str]] = None
    prerequisites: Optional[List[str]] = None


class Module(ModuleBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True