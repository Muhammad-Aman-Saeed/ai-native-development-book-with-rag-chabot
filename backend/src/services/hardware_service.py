from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.hardware_component import HardwareComponent, HardwareComponentCreate, HardwareComponentUpdate
from src.models.database import HardwareComponentDB
import uuid
from datetime import datetime


class HardwareService:
    def __init__(self, db: Session):
        self.db = db

    def create_hardware_component(self, component_data: HardwareComponentCreate) -> HardwareComponent:
        """Create a new hardware component"""
        db_component = HardwareComponentDB(
            id=str(uuid.uuid4()),
            name=component_data.name,
            category=component_data.category,
            description=component_data.description,
            price_usd=component_data.price_usd,
            recommended=component_data.recommended,
            alternatives=component_data.alternatives,
            compatibility=component_data.compatibility,
            source_url=component_data.source_url,
            last_updated=datetime.utcnow()
        )
        
        self.db.add(db_component)
        self.db.commit()
        self.db.refresh(db_component)
        
        return HardwareComponent(
            id=db_component.id,
            name=db_component.name,
            category=db_component.category,
            description=db_component.description,
            price_usd=db_component.price_usd,
            recommended=db_component.recommended,
            alternatives=db_component.alternatives,
            compatibility=db_component.compatibility,
            source_url=db_component.source_url,
            last_updated=db_component.last_updated
        )

    def get_hardware_component_by_id(self, component_id: str) -> Optional[HardwareComponent]:
        """Get a hardware component by its ID"""
        db_component = self.db.query(HardwareComponentDB).filter(HardwareComponentDB.id == component_id).first()
        
        if not db_component:
            return None
            
        return HardwareComponent(
            id=db_component.id,
            name=db_component.name,
            category=db_component.category,
            description=db_component.description,
            price_usd=db_component.price_usd,
            recommended=db_component.recommended,
            alternatives=db_component.alternatives,
            compatibility=db_component.compatibility,
            source_url=db_component.source_url,
            last_updated=db_component.last_updated
        )

    def get_hardware_components_by_category(self, category: str) -> List[HardwareComponent]:
        """Get all hardware components in a specific category"""
        db_components = self.db.query(HardwareComponentDB).filter(HardwareComponentDB.category == category).all()
        
        return [
            HardwareComponent(
                id=db_component.id,
                name=db_component.name,
                category=db_component.category,
                description=db_component.description,
                price_usd=db_component.price_usd,
                recommended=db_component.recommended,
                alternatives=db_component.alternatives,
                compatibility=db_component.compatibility,
                source_url=db_component.source_url,
                last_updated=db_component.last_updated
            )
            for db_component in db_components
        ]

    def get_all_hardware_components(self) -> List[HardwareComponent]:
        """Get all hardware components"""
        db_components = self.db.query(HardwareComponentDB).all()
        
        return [
            HardwareComponent(
                id=db_component.id,
                name=db_component.name,
                category=db_component.category,
                description=db_component.description,
                price_usd=db_component.price_usd,
                recommended=db_component.recommended,
                alternatives=db_component.alternatives,
                compatibility=db_component.compatibility,
                source_url=db_component.source_url,
                last_updated=db_component.last_updated
            )
            for db_component in db_components
        ]

    def update_hardware_component(self, component_id: str, component_data: HardwareComponentUpdate) -> Optional[HardwareComponent]:
        """Update a hardware component"""
        db_component = self.db.query(HardwareComponentDB).filter(HardwareComponentDB.id == component_id).first()
        
        if not db_component:
            return None
            
        # Update fields that are provided
        update_data = component_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_component, field, value)
        
        db_component.last_updated = datetime.utcnow()
        
        self.db.commit()
        self.db.refresh(db_component)
        
        return HardwareComponent(
            id=db_component.id,
            name=db_component.name,
            category=db_component.category,
            description=db_component.description,
            price_usd=db_component.price_usd,
            recommended=db_component.recommended,
            alternatives=db_component.alternatives,
            compatibility=db_component.compatibility,
            source_url=db_component.source_url,
            last_updated=db_component.last_updated
        )

    def delete_hardware_component(self, component_id: str) -> bool:
        """Delete a hardware component"""
        db_component = self.db.query(HardwareComponentDB).filter(HardwareComponentDB.id == component_id).first()
        
        if not db_component:
            return False
            
        self.db.delete(db_component)
        self.db.commit()
        
        return True

    def search_hardware_components(self, query: str) -> List[HardwareComponent]:
        """Search for hardware components by name or description"""
        db_components = self.db.query(HardwareComponentDB).filter(
            HardwareComponentDB.name.contains(query) | 
            HardwareComponentDB.description.contains(query)
        ).all()
        
        return [
            HardwareComponent(
                id=db_component.id,
                name=db_component.name,
                category=db_component.category,
                description=db_component.description,
                price_usd=db_component.price_usd,
                recommended=db_component.recommended,
                alternatives=db_component.alternatives,
                compatibility=db_component.compatibility,
                source_url=db_component.source_url,
                last_updated=db_component.last_updated
            )
            for db_component in db_components
        ]