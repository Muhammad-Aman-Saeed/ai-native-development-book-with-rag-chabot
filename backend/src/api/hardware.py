from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from src.models.database import get_db
from src.models.hardware_component import HardwareComponent, HardwareComponentCreate, HardwareComponentUpdate
from src.services.hardware_service import HardwareService
from src.utils.logging import log_info, log_error

router = APIRouter()


@router.get("/components", response_model=dict)
async def get_hardware_components(
    category: str = None,
    db: Session = Depends(get_db)
):
    """Get all hardware components or filter by category"""
    try:
        log_info("Fetching hardware components", "hardware_api")
        hardware_service = HardwareService(db)
        
        if category:
            components = hardware_service.get_hardware_components_by_category(category)
            log_info(f"Found {len(components)} components in category {category}", "hardware_api")
        else:
            components = hardware_service.get_all_hardware_components()
            log_info(f"Found {len(components)} total hardware components", "hardware_api")
        
        return {
            "components": [component.model_dump() for component in components]
        }
    except Exception as e:
        error_msg = log_error(e, "get_hardware_components")
        raise HTTPException(status_code=500, detail=error_msg)


@router.get("/components/{component_id}", response_model=dict)
async def get_hardware_component(component_id: str, db: Session = Depends(get_db)):
    """Get a specific hardware component by ID"""
    try:
        log_info(f"Fetching hardware component {component_id}", "hardware_api")
        hardware_service = HardwareService(db)
        component = hardware_service.get_hardware_component_by_id(component_id)
        
        if not component:
            raise HTTPException(status_code=404, detail="Hardware component not found")
        
        return {
            "component": component.model_dump()
        }
    except HTTPException:
        raise
    except Exception as e:
        error_msg = log_error(e, f"get_hardware_component for id {component_id}")
        raise HTTPException(status_code=500, detail=error_msg)


@router.post("/components", response_model=dict)
async def create_hardware_component(
    component_data: HardwareComponentCreate,
    db: Session = Depends(get_db)
):
    """Create a new hardware component"""
    try:
        log_info(f"Creating hardware component: {component_data.name}", "hardware_api")
        hardware_service = HardwareService(db)
        component = hardware_service.create_hardware_component(component_data)
        
        return {
            "component": component.model_dump(),
            "message": "Hardware component created successfully"
        }
    except Exception as e:
        error_msg = log_error(e, f"create_hardware_component for {component_data.name}")
        raise HTTPException(status_code=500, detail=error_msg)


@router.put("/components/{component_id}", response_model=dict)
async def update_hardware_component(
    component_id: str,
    component_data: HardwareComponentUpdate,
    db: Session = Depends(get_db)
):
    """Update a hardware component"""
    try:
        log_info(f"Updating hardware component {component_id}", "hardware_api")
        hardware_service = HardwareService(db)
        updated_component = hardware_service.update_hardware_component(component_id, component_data)
        
        if not updated_component:
            raise HTTPException(status_code=404, detail="Hardware component not found")
        
        return {
            "component": updated_component.model_dump(),
            "message": "Hardware component updated successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        error_msg = log_error(e, f"update_hardware_component for id {component_id}")
        raise HTTPException(status_code=500, detail=error_msg)


@router.delete("/components/{component_id}", response_model=dict)
async def delete_hardware_component(component_id: str, db: Session = Depends(get_db)):
    """Delete a hardware component"""
    try:
        log_info(f"Deleting hardware component {component_id}", "hardware_api")
        hardware_service = HardwareService(db)
        success = hardware_service.delete_hardware_component(component_id)
        
        if not success:
            raise HTTPException(status_code=404, detail="Hardware component not found")
        
        return {
            "message": "Hardware component deleted successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        error_msg = log_error(e, f"delete_hardware_component for id {component_id}")
        raise HTTPException(status_code=500, detail=error_msg)


@router.get("/search", response_model=dict)
async def search_hardware_components(q: str, db: Session = Depends(get_db)):
    """Search for hardware components by name or description"""
    try:
        log_info(f"Searching hardware components for query: {q}", "hardware_api")
        hardware_service = HardwareService(db)
        results = hardware_service.search_hardware_components(q)
        
        return {
            "results": [component.model_dump() for component in results],
            "total": len(results)
        }
    except Exception as e:
        error_msg = log_error(e, f"search_hardware_components for query {q}")
        raise HTTPException(status_code=500, detail=error_msg)