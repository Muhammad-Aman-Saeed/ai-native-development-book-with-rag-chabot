from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class WeeklyScheduleBase(BaseModel):
    week_number: int
    module_id: str
    title: str
    topics: List[str]
    readings: List[str]
    assignments: List[str]
    learning_objectives: List[str]
    estimated_effort: Optional[str] = None


class WeeklyScheduleCreate(WeeklyScheduleBase):
    pass


class WeeklyScheduleUpdate(BaseModel):
    title: Optional[str] = None
    topics: Optional[List[str]] = None
    readings: Optional[List[str]] = None
    assignments: Optional[List[str]] = None
    learning_objectives: Optional[List[str]] = None
    estimated_effort: Optional[str] = None


class WeeklySchedule(WeeklyScheduleBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True