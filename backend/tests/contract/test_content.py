import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.models.module import Module

client = TestClient(app)

def test_get_modules_contract():
    """Contract test for /content/modules endpoint"""
    response = client.get("/api/v1/content/modules")
    
    # Check status code
    assert response.status_code == 200
    
    # Check response structure
    data = response.json()
    assert "modules" in data
    assert isinstance(data["modules"], list)
    
    # If modules exist, check their structure
    if len(data["modules"]) > 0:
        module = data["modules"][0]
        assert "id" in module
        assert "name" in module
        assert "description" in module
        assert "order" in module


def test_get_module_pages_contract():
    """Contract test for /content/{module_id}/pages endpoint"""
    # Test with a sample module ID
    response = client.get("/api/v1/content/sample-module-id/pages")
    
    # Check status code (should be 200 or 404 if module doesn't exist)
    assert response.status_code in [200, 404]
    
    if response.status_code == 200:
        data = response.json()
        assert "pages" in data
        assert isinstance(data["pages"], list)
        
        # If pages exist, check their structure
        if len(data["pages"]) > 0:
            page = data["pages"][0]
            assert "id" in page
            assert "title" in page
            assert "url" in page


def test_search_content_contract():
    """Contract test for /content/search endpoint"""
    response = client.get("/api/v1/content/search?q=test")
    
    # Check status code
    assert response.status_code == 200
    
    # Check response structure
    data = response.json()
    assert "results" in data
    assert "total" in data
    assert isinstance(data["results"], list)
    
    # If results exist, check their structure
    if len(data["results"]) > 0:
        result = data["results"][0]
        assert "id" in result
        assert "title" in result
        assert "url" in result
        assert "excerpt" in result
        assert "module" in result