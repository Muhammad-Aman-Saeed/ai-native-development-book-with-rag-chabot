from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class HardwareComponentBase(BaseModel):
    name: str
    category: str
    description: str
    price_usd: float
    recommended: bool = False
    alternatives: List[str] = []
    compatibility: Optional[Dict[str, Any]] = {}
    source_url: Optional[str] = None


class HardwareComponentCreate(HardwareComponentBase):
    pass


class HardwareComponentUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    price_usd: Optional[float] = None
    recommended: Optional[bool] = None
    alternatives: Optional[List[str]] = None
    compatibility: Optional[Dict[str, Any]] = None
    source_url: Optional[str] = None


class HardwareComponent(HardwareComponentBase):
    id: str
    last_updated: datetime

    class Config:
        from_attributes = True