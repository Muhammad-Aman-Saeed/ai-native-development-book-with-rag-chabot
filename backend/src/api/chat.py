from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Dict, Any, Optional
import html
import re
from pydantic import BaseModel
from src.models.database import get_db
from src.models.user_query import UserQueryCreate
from src.services.chat_service import ChatService
from src.utils.logging import log_info, log_error

router = APIRouter()

class ChatQueryRequest(BaseModel):
    query: str
    session_id: str
    selected_text: Optional[str] = None

def sanitize_input(input_text: str) -> str:
    """
    Sanitize input to prevent injection attacks
    """
    if not input_text:
        return input_text

    # Remove potentially dangerous characters/sequences
    # Remove script tags
    sanitized = re.sub(r'<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>', '', input_text, flags=re.IGNORECASE)
    # Remove javascript: urls
    sanitized = re.sub(r'javascript:', '', sanitized, flags=re.IGNORECASE)
    # Remove data: urls
    sanitized = re.sub(r'data:', '', sanitized, flags=re.IGNORECASE)
    # Escape HTML characters
    sanitized = html.escape(sanitized)

    return sanitized

def validate_query(query: str) -> bool:
    """
    Validate query meets requirements
    """
    if not query or len(query.strip()) == 0:
        return False

    if len(query) > 1000:  # Max 1000 characters
        return False

    return True

def validate_session_id(session_id: str) -> bool:
    """
    Validate session ID meets requirements
    """
    if not session_id or len(session_id.strip()) == 0:
        return False

    # Basic pattern: alphanumeric, hyphens, underscores, dots, max 100 chars
    if not re.match(r'^[a-zA-Z0-9._-]{1,100}$', session_id):
        return False

    return True

@router.post("/query", response_model=Dict[str, Any])
async def chat_query(
    request: ChatQueryRequest,
    db: Session = Depends(get_db)
):
    """
    Submit a query to the RAG chatbot
    """
    try:
        # Validate inputs
        if not validate_query(request.query):
            raise HTTPException(status_code=400, detail="Invalid query: query is required and must be 1-1000 characters")

        if not validate_session_id(request.session_id):
            raise HTTPException(status_code=400, detail="Invalid session ID: must be 1-100 alphanumeric characters with allowed special characters (-, _, .)")

        # Sanitize inputs
        sanitized_query = sanitize_input(request.query)
        sanitized_session_id = sanitize_input(request.session_id)
        sanitized_selected_text = sanitize_input(request.selected_text) if request.selected_text else None

        log_info(f"Processing chat query for session {sanitized_session_id}", "chat_api")

        chat_service = ChatService(db)
        response = chat_service.generate_response(sanitized_query, sanitized_session_id, sanitized_selected_text)

        # Extract source chunk IDs from the response metadata or content
        source_chunks = response.source_chunks if hasattr(response, 'source_chunks') else []

        return {
            "id": response.id,
            "query": sanitized_query,
            "response": response.response_text,
            "sources": [
                {"id": chunk_id, "title": "Relevant Content", "url": f"/docs/content/{chunk_id}"}
                for chunk_id in source_chunks
            ],
            "confidence": response.confidence_score
        }
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        error_msg = log_error(e, "chat_query")
        raise HTTPException(status_code=500, detail=error_msg)


@router.get("/session/{session_id}/history", response_model=Dict[str, Any])
async def get_chat_history(session_id: str, db: Session = Depends(get_db)):
    """
    Retrieve chat history for a session
    """
    try:
        # Validate session ID
        if not validate_session_id(session_id):
            raise HTTPException(status_code=400, detail="Invalid session ID: must be 1-100 alphanumeric characters with allowed special characters (-, _, .)")

        # Sanitize session ID
        sanitized_session_id = sanitize_input(session_id)

        log_info(f"Fetching chat history for session {sanitized_session_id}", "chat_api")

        chat_service = ChatService(db)
        history = chat_service.get_chat_history(sanitized_session_id)

        return {
            "session_id": sanitized_session_id,
            "history": history
        }
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        error_msg = log_error(e, f"get_chat_history for session {session_id}")
        raise HTTPException(status_code=500, detail=error_msg)