from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.database import ModuleDB
from src.models.module import Module, ModuleCreate, ModuleUpdate
import uuid
from datetime import datetime


class ModuleService:
    def __init__(self, db: Session):
        self.db = db

    def create_module(self, module_data: ModuleCreate) -> Module:
        """Create a new module"""
        db_module = ModuleDB(
            id=str(uuid.uuid4()),
            name=module_data.name,
            number=module_data.number,
            description=module_data.description,
            order=module_data.order,
            estimated_duration=module_data.estimated_duration,
            learning_objectives=module_data.learning_objectives,
            prerequisites=module_data.prerequisites,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        self.db.add(db_module)
        self.db.commit()
        self.db.refresh(db_module)
        
        # Convert to Pydantic model for response
        return Module(
            id=db_module.id,
            name=db_module.name,
            number=db_module.number,
            description=db_module.description,
            order=db_module.order,
            estimated_duration=db_module.estimated_duration,
            learning_objectives=db_module.learning_objectives,
            prerequisites=db_module.prerequisites,
            created_at=db_module.created_at,
            updated_at=db_module.updated_at
        )

    def get_module_by_id(self, module_id: str) -> Optional[Module]:
        """Get a module by its ID"""
        db_module = self.db.query(ModuleDB).filter(ModuleDB.id == module_id).first()
        
        if not db_module:
            return None
            
        return Module(
            id=db_module.id,
            name=db_module.name,
            number=db_module.number,
            description=db_module.description,
            order=db_module.order,
            estimated_duration=db_module.estimated_duration,
            learning_objectives=db_module.learning_objectives,
            prerequisites=db_module.prerequisites,
            created_at=db_module.created_at,
            updated_at=db_module.updated_at
        )

    def get_all_modules(self) -> List[Module]:
        """Get all modules ordered by their order field"""
        db_modules = self.db.query(ModuleDB).order_by(ModuleDB.order).all()
        
        return [
            Module(
                id=db_module.id,
                name=db_module.name,
                number=db_module.number,
                description=db_module.description,
                order=db_module.order,
                estimated_duration=db_module.estimated_duration,
                learning_objectives=db_module.learning_objectives,
                prerequisites=db_module.prerequisites,
                created_at=db_module.created_at,
                updated_at=db_module.updated_at
            )
            for db_module in db_modules
        ]

    def update_module(self, module_id: str, module_data: ModuleUpdate) -> Optional[Module]:
        """Update a module"""
        db_module = self.db.query(ModuleDB).filter(ModuleDB.id == module_id).first()
        
        if not db_module:
            return None
            
        # Update fields that are provided
        update_data = module_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_module, field, value)
        
        db_module.updated_at = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(db_module)
        
        return Module(
            id=db_module.id,
            name=db_module.name,
            number=db_module.number,
            description=db_module.description,
            order=db_module.order,
            estimated_duration=db_module.estimated_duration,
            learning_objectives=db_module.learning_objectives,
            prerequisites=db_module.prerequisites,
            created_at=db_module.created_at,
            updated_at=db_module.updated_at
        )

    def delete_module(self, module_id: str) -> bool:
        """Delete a module"""
        db_module = self.db.query(ModuleDB).filter(ModuleDB.id == module_id).first()
        
        if not db_module:
            return False
            
        self.db.delete(db_module)
        self.db.commit()
        
        return True