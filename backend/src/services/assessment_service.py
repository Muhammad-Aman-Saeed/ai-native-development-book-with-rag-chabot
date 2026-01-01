from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.assessment import Assessment, AssessmentCreate, AssessmentUpdate, Question
from src.models.database import AssessmentDB
import uuid
from datetime import datetime


class AssessmentService:
    def __init__(self, db: Session):
        self.db = db

    def create_assessment(self, assessment_data: AssessmentCreate) -> Assessment:
        """Create a new assessment"""
        db_assessment = AssessmentDB(
            id=str(uuid.uuid4()),
            title=assessment_data.title,
            module_id=assessment_data.module_id,
            type=assessment_data.type,
            difficulty=assessment_data.difficulty,
            questions=[q.model_dump() for q in assessment_data.questions],
            instructions=assessment_data.instructions,
            estimated_duration=assessment_data.estimated_duration,
            scoring_guide=assessment_data.scoring_guide,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        self.db.add(db_assessment)
        self.db.commit()
        self.db.refresh(db_assessment)
        
        return Assessment(
            id=db_assessment.id,
            title=db_assessment.title,
            module_id=db_assessment.module_id,
            type=db_assessment.type,
            difficulty=db_assessment.difficulty,
            questions=[Question(**q) for q in db_assessment.questions],
            instructions=db_assessment.instructions,
            estimated_duration=db_assessment.estimated_duration,
            scoring_guide=db_assessment.scoring_guide,
            created_at=db_assessment.created_at,
            updated_at=db_assessment.updated_at
        )

    def get_assessment_by_id(self, assessment_id: str) -> Optional[Assessment]:
        """Get an assessment by its ID"""
        db_assessment = self.db.query(AssessmentDB).filter(AssessmentDB.id == assessment_id).first()
        
        if not db_assessment:
            return None
            
        return Assessment(
            id=db_assessment.id,
            title=db_assessment.title,
            module_id=db_assessment.module_id,
            type=db_assessment.type,
            difficulty=db_assessment.difficulty,
            questions=[Question(**q) for q in db_assessment.questions],
            instructions=db_assessment.instructions,
            estimated_duration=db_assessment.estimated_duration,
            scoring_guide=db_assessment.scoring_guide,
            created_at=db_assessment.created_at,
            updated_at=db_assessment.updated_at
        )

    def get_assessments_by_module(self, module_id: str) -> List[Assessment]:
        """Get all assessments for a specific module"""
        db_assessments = self.db.query(AssessmentDB).filter(AssessmentDB.module_id == module_id).all()
        
        return [
            Assessment(
                id=db_assessment.id,
                title=db_assessment.title,
                module_id=db_assessment.module_id,
                type=db_assessment.type,
                difficulty=db_assessment.difficulty,
                questions=[Question(**q) for q in db_assessment.questions],
                instructions=db_assessment.instructions,
                estimated_duration=db_assessment.estimated_duration,
                scoring_guide=db_assessment.scoring_guide,
                created_at=db_assessment.created_at,
                updated_at=db_assessment.updated_at
            )
            for db_assessment in db_assessments
        ]

    def get_all_assessments(self) -> List[Assessment]:
        """Get all assessments"""
        db_assessments = self.db.query(AssessmentDB).all()
        
        return [
            Assessment(
                id=db_assessment.id,
                title=db_assessment.title,
                module_id=db_assessment.module_id,
                type=db_assessment.type,
                difficulty=db_assessment.difficulty,
                questions=[Question(**q) for q in db_assessment.questions],
                instructions=db_assessment.instructions,
                estimated_duration=db_assessment.estimated_duration,
                scoring_guide=db_assessment.scoring_guide,
                created_at=db_assessment.created_at,
                updated_at=db_assessment.updated_at
            )
            for db_assessment in db_assessments
        ]

    def update_assessment(self, assessment_id: str, assessment_data: AssessmentUpdate) -> Optional[Assessment]:
        """Update an assessment"""
        db_assessment = self.db.query(AssessmentDB).filter(AssessmentDB.id == assessment_id).first()
        
        if not db_assessment:
            return None
            
        # Update fields that are provided
        update_data = assessment_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_assessment, field, value)
        
        db_assessment.updated_at = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(db_assessment)
        
        return Assessment(
            id=db_assessment.id,
            title=db_assessment.title,
            module_id=db_assessment.module_id,
            type=db_assessment.type,
            difficulty=db_assessment.difficulty,
            questions=[Question(**q) for q in db_assessment.questions],
            instructions=db_assessment.instructions,
            estimated_duration=db_assessment.estimated_duration,
            scoring_guide=db_assessment.scoring_guide,
            created_at=db_assessment.created_at,
            updated_at=db_assessment.updated_at
        )

    def delete_assessment(self, assessment_id: str) -> bool:
        """Delete an assessment"""
        db_assessment = self.db.query(AssessmentDB).filter(AssessmentDB.id == assessment_id).first()
        
        if not db_assessment:
            return False
            
        self.db.delete(db_assessment)
        self.db.commit()
        
        return True