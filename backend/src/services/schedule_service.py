from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.weekly_schedule import WeeklySchedule, WeeklyScheduleCreate, WeeklyScheduleUpdate
from src.models.database import WeeklyScheduleDB
import uuid
from datetime import datetime


class ScheduleService:
    def __init__(self, db: Session):
        self.db = db

    def create_weekly_schedule(self, schedule_data: WeeklyScheduleCreate) -> WeeklySchedule:
        """Create a new weekly schedule"""
        db_schedule = WeeklyScheduleDB(
            id=str(uuid.uuid4()),
            week_number=schedule_data.week_number,
            module_id=schedule_data.module_id,
            title=schedule_data.title,
            topics=schedule_data.topics,
            readings=schedule_data.readings,
            assignments=schedule_data.assignments,
            learning_objectives=schedule_data.learning_objectives,
            estimated_effort=schedule_data.estimated_effort,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        self.db.add(db_schedule)
        self.db.commit()
        self.db.refresh(db_schedule)
        
        return WeeklySchedule(
            id=db_schedule.id,
            week_number=db_schedule.week_number,
            module_id=db_schedule.module_id,
            title=db_schedule.title,
            topics=db_schedule.topics,
            readings=db_schedule.readings,
            assignments=db_schedule.assignments,
            learning_objectives=db_schedule.learning_objectives,
            estimated_effort=db_schedule.estimated_effort,
            created_at=db_schedule.created_at,
            updated_at=db_schedule.updated_at
        )

    def get_schedule_by_id(self, schedule_id: str) -> Optional[WeeklySchedule]:
        """Get a weekly schedule by its ID"""
        db_schedule = self.db.query(WeeklyScheduleDB).filter(WeeklyScheduleDB.id == schedule_id).first()
        
        if not db_schedule:
            return None
            
        return WeeklySchedule(
            id=db_schedule.id,
            week_number=db_schedule.week_number,
            module_id=db_schedule.module_id,
            title=db_schedule.title,
            topics=db_schedule.topics,
            readings=db_schedule.readings,
            assignments=db_schedule.assignments,
            learning_objectives=db_schedule.learning_objectives,
            estimated_effort=db_schedule.estimated_effort,
            created_at=db_schedule.created_at,
            updated_at=db_schedule.updated_at
        )

    def get_schedule_by_week_and_module(self, week_number: int, module_id: str) -> Optional[WeeklySchedule]:
        """Get a weekly schedule by week number and module ID"""
        db_schedule = self.db.query(WeeklyScheduleDB).filter(
            WeeklyScheduleDB.week_number == week_number,
            WeeklyScheduleDB.module_id == module_id
        ).first()
        
        if not db_schedule:
            return None
            
        return WeeklySchedule(
            id=db_schedule.id,
            week_number=db_schedule.week_number,
            module_id=db_schedule.module_id,
            title=db_schedule.title,
            topics=db_schedule.topics,
            readings=db_schedule.readings,
            assignments=db_schedule.assignments,
            learning_objectives=db_schedule.learning_objectives,
            estimated_effort=db_schedule.estimated_effort,
            created_at=db_schedule.created_at,
            updated_at=db_schedule.updated_at
        )

    def get_schedules_by_module(self, module_id: str) -> List[WeeklySchedule]:
        """Get all weekly schedules for a specific module"""
        db_schedules = self.db.query(WeeklyScheduleDB).filter(WeeklyScheduleDB.module_id == module_id).order_by(WeeklyScheduleDB.week_number).all()
        
        return [
            WeeklySchedule(
                id=db_schedule.id,
                week_number=db_schedule.week_number,
                module_id=db_schedule.module_id,
                title=db_schedule.title,
                topics=db_schedule.topics,
                readings=db_schedule.readings,
                assignments=db_schedule.assignments,
                learning_objectives=db_schedule.learning_objectives,
                estimated_effort=db_schedule.estimated_effort,
                created_at=db_schedule.created_at,
                updated_at=db_schedule.updated_at
            )
            for db_schedule in db_schedules
        ]

    def get_all_schedules(self) -> List[WeeklySchedule]:
        """Get all weekly schedules"""
        db_schedules = self.db.query(WeeklyScheduleDB).order_by(
            WeeklyScheduleDB.module_id, WeeklyScheduleDB.week_number
        ).all()
        
        return [
            WeeklySchedule(
                id=db_schedule.id,
                week_number=db_schedule.week_number,
                module_id=db_schedule.module_id,
                title=db_schedule.title,
                topics=db_schedule.topics,
                readings=db_schedule.readings,
                assignments=db_schedule.assignments,
                learning_objectives=db_schedule.learning_objectives,
                estimated_effort=db_schedule.estimated_effort,
                created_at=db_schedule.created_at,
                updated_at=db_schedule.updated_at
            )
            for db_schedule in db_schedules
        ]

    def update_schedule(self, schedule_id: str, schedule_data: WeeklyScheduleUpdate) -> Optional[WeeklySchedule]:
        """Update a weekly schedule"""
        db_schedule = self.db.query(WeeklyScheduleDB).filter(WeeklyScheduleDB.id == schedule_id).first()
        
        if not db_schedule:
            return None
            
        # Update fields that are provided
        update_data = schedule_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_schedule, field, value)
        
        db_schedule.updated_at = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(db_schedule)
        
        return WeeklySchedule(
            id=db_schedule.id,
            week_number=db_schedule.week_number,
            module_id=db_schedule.module_id,
            title=db_schedule.title,
            topics=db_schedule.topics,
            readings=db_schedule.readings,
            assignments=db_schedule.assignments,
            learning_objectives=db_schedule.learning_objectives,
            estimated_effort=db_schedule.estimated_effort,
            created_at=db_schedule.created_at,
            updated_at=db_schedule.updated_at
        )

    def delete_schedule(self, schedule_id: str) -> bool:
        """Delete a weekly schedule"""
        db_schedule = self.db.query(WeeklyScheduleDB).filter(WeeklyScheduleDB.id == schedule_id).first()
        
        if not db_schedule:
            return False
            
        self.db.delete(db_schedule)
        self.db.commit()
        
        return True