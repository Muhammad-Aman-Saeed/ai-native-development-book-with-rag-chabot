import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_api_response_structure_accessibility():
    """Test that API responses have proper structure for accessibility tools"""
    response = client.get("/api/v1/content/modules")
    
    # Check that response has proper structure
    assert response.status_code == 200
    data = response.json()
    
    # Verify modules exist in response
    assert "modules" in data
    assert isinstance(data["modules"], list)


def test_error_handling_for_accessibility():
    """Test that error responses are accessible"""
    response = client.get("/api/v1/content/nonexistent-module/pages")
    
    # Check that error responses have proper structure
    assert response.status_code in [404, 200]  # 404 if not found, 200 if empty list
    
    if response.status_code == 404:
        error_data = response.json()
        assert "detail" in error_data


def test_content_search_accessibility():
    """Test that search results are properly structured"""
    response = client.get("/api/v1/content/search?q=test")
    
    assert response.status_code == 200
    data = response.json()
    
    # Verify search results have proper structure
    assert "results" in data
    assert "total" in data
    assert isinstance(data["results"], list)
    assert isinstance(data["total"], int)