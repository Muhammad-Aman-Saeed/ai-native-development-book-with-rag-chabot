import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_chat_query_contract():
    """Contract test for /chat/query endpoint"""
    # Test the structure of the request and response
    response = client.post(
        "/api/v1/chat/query",
        json={
            "query": "What is ROS 2?",
            "session_id": "test-session-123"
        }
    )
    
    # Check status code
    assert response.status_code in [200, 422]  # 422 for validation errors
    
    if response.status_code == 200:
        data = response.json()
        
        # Check response structure
        assert "id" in data
        assert "query" in data
        assert "response" in data
        assert "sources" in data
        assert "confidence" in data
        
        # Check data types
        assert isinstance(data["id"], str)
        assert isinstance(data["query"], str)
        assert isinstance(data["response"], str)
        assert isinstance(data["sources"], list)
        assert isinstance(data["confidence"], (int, float))


def test_chat_history_contract():
    """Contract test for /chat/session/{session_id}/history endpoint"""
    response = client.get("/api/v1/chat/session/test-session-123/history")
    
    # Check status code
    assert response.status_code in [200, 404, 422]  # 404 if session doesn't exist, 422 for validation errors
    
    if response.status_code == 200:
        data = response.json()
        
        # Check response structure
        assert "session_id" in data
        assert "history" in data
        
        # Check data types
        assert isinstance(data["session_id"], str)
        assert isinstance(data["history"], list)
        
        # If history exists, check its structure
        if len(data["history"]) > 0:
            history_item = data["history"][0]
            assert "query_id" in history_item
            assert "query" in history_item
            assert "response" in history_item
            assert "timestamp" in history_item