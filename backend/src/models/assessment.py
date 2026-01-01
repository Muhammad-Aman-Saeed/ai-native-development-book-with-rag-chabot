from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


class Question(BaseModel):
    id: str
    text: str
    type: str  # multiple_choice, short_answer, essay, etc.
    options: Optional[List[str]] = None  # For multiple choice questions
    correct_answer: Optional[str] = None  # For auto-gradable questions
    points: int = 1


class AssessmentBase(BaseModel):
    title: str
    module_id: str
    type: str  # quiz, exercise, assignment, project
    difficulty: str  # beginner, intermediate, advanced
    questions: List[Question]
    instructions: str
    estimated_duration: Optional[str] = None
    scoring_guide: Optional[Dict[str, Any]] = {}


class AssessmentCreate(AssessmentBase):
    pass


class AssessmentUpdate(BaseModel):
    title: Optional[str] = None
    type: Optional[str] = None
    difficulty: Optional[str] = None
    questions: Optional[List[Question]] = None
    instructions: Optional[str] = None
    estimated_duration: Optional[str] = None
    scoring_guide: Optional[Dict[str, Any]] = None


class Assessment(AssessmentBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True