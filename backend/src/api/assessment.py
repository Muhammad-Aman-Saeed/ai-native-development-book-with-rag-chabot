from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from src.models.database import get_db
from src.models.assessment import Assessment, AssessmentCreate, AssessmentUpdate
from src.services.assessment_service import AssessmentService
from src.utils.logging import log_info, log_error

router = APIRouter()


@router.get("/modules/{module_id}", response_model=dict)
async def get_assessments_by_module(module_id: str, db: Session = Depends(get_db)):
    """Get all assessments for a specific module"""
    try:
        log_info(f"Fetching assessments for module {module_id}", "assessment_api")
        assessment_service = AssessmentService(db)
        assessments = assessment_service.get_assessments_by_module(module_id)
        
        return {
            "assessments": [assessment.model_dump() for assessment in assessments]
        }
    except Exception as e:
        error_msg = log_error(e, f"get_assessments_by_module for module {module_id}")
        raise HTTPException(status_code=500, detail=error_msg)


@router.get("/{assessment_id}", response_model=dict)
async def get_assessment(assessment_id: str, db: Session = Depends(get_db)):
    """Get a specific assessment by ID"""
    try:
        log_info(f"Fetching assessment {assessment_id}", "assessment_api")
        assessment_service = AssessmentService(db)
        assessment = assessment_service.get_assessment_by_id(assessment_id)
        
        if not assessment:
            raise HTTPException(status_code=404, detail="Assessment not found")
        
        return {
            "assessment": assessment.model_dump()
        }
    except HTTPException:
        raise
    except Exception as e:
        error_msg = log_error(e, f"get_assessment for id {assessment_id}")
        raise HTTPException(status_code=500, detail=error_msg)


@router.post("/", response_model=dict)
async def create_assessment(assessment_data: AssessmentCreate, db: Session = Depends(get_db)):
    """Create a new assessment"""
    try:
        log_info(f"Creating assessment: {assessment_data.title}", "assessment_api")
        assessment_service = AssessmentService(db)
        assessment = assessment_service.create_assessment(assessment_data)
        
        return {
            "assessment": assessment.model_dump(),
            "message": "Assessment created successfully"
        }
    except Exception as e:
        error_msg = log_error(e, f"create_assessment for {assessment_data.title}")
        raise HTTPException(status_code=500, detail=error_msg)


@router.put("/{assessment_id}", response_model=dict)
async def update_assessment(
    assessment_id: str,
    assessment_data: AssessmentUpdate,
    db: Session = Depends(get_db)
):
    """Update an assessment"""
    try:
        log_info(f"Updating assessment {assessment_id}", "assessment_api")
        assessment_service = AssessmentService(db)
        updated_assessment = assessment_service.update_assessment(assessment_id, assessment_data)
        
        if not updated_assessment:
            raise HTTPException(status_code=404, detail="Assessment not found")
        
        return {
            "assessment": updated_assessment.model_dump(),
            "message": "Assessment updated successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        error_msg = log_error(e, f"update_assessment for id {assessment_id}")
        raise HTTPException(status_code=500, detail=error_msg)


@router.delete("/{assessment_id}", response_model=dict)
async def delete_assessment(assessment_id: str, db: Session = Depends(get_db)):
    """Delete an assessment"""
    try:
        log_info(f"Deleting assessment {assessment_id}", "assessment_api")
        assessment_service = AssessmentService(db)
        success = assessment_service.delete_assessment(assessment_id)
        
        if not success:
            raise HTTPException(status_code=404, detail="Assessment not found")
        
        return {
            "message": "Assessment deleted successfully"
        }
    except HTTPException:
        raise
    except Exception as e:
        error_msg = log_error(e, f"delete_assessment for id {assessment_id}")
        raise HTTPException(status_code=500, detail=error_msg)


@router.get("/", response_model=dict)
async def get_all_assessments(db: Session = Depends(get_db)):
    """Get all assessments"""
    try:
        log_info("Fetching all assessments", "assessment_api")
        assessment_service = AssessmentService(db)
        assessments = assessment_service.get_all_assessments()
        
        return {
            "assessments": [assessment.model_dump() for assessment in assessments],
            "total": len(assessments)
        }
    except Exception as e:
        error_msg = log_error(e, "get_all_assessments")
        raise HTTPException(status_code=500, detail=error_msg)