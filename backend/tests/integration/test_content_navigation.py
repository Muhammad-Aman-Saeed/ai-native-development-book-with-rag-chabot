import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.services.module_service import ModuleService
from src.services.content_service import ContentService
from unittest.mock import Mock, patch

client = TestClient(app)

def test_content_navigation_integration():
    """Integration test for textbook content navigation"""
    
    # Test getting all modules
    response = client.get("/api/v1/content/modules")
    assert response.status_code == 200
    
    modules_data = response.json()
    assert "modules" in modules_data
    
    # If there are modules, test getting pages for the first one
    if len(modules_data["modules"]) > 0:
        first_module = modules_data["modules"][0]
        module_id = first_module["id"]
        
        response = client.get(f"/api/v1/content/{module_id}/pages")
        assert response.status_code in [200, 404]  # 404 if module has no pages yet


def test_content_search_integration():
    """Integration test for content search functionality"""
    
    # Test searching for content
    response = client.get("/api/v1/content/search?q=robotics")
    assert response.status_code == 200
    
    search_data = response.json()
    assert "results" in search_data
    assert "total" in search_data
    assert isinstance(search_data["results"], list)


def test_content_navigation_with_mocked_services():
    """Integration test using mocked services to simulate full workflow"""
    
    # Mock the services to avoid needing a real database
    with patch('src.api.content.module_service') as mock_module_service, \
         patch('src.api.content.content_service') as mock_content_service:
        
        # Mock return values
        mock_module_service.get_all_modules.return_value = [
            {"id": "module-1", "name": "Module 1", "description": "Test module", "order": 1}
        ]
        
        mock_content_service.search_content.return_value = {
            "results": [
                {"id": "content-1", "title": "Test Content", "url": "/test", "excerpt": "Test excerpt", "module": "Module 1"}
            ],
            "total": 1
        }
        
        # Test modules endpoint
        response = client.get("/api/v1/content/modules")
        assert response.status_code == 200
        
        # Test search endpoint
        response = client.get("/api/v1/content/search?q=test")
        assert response.status_code == 200
        
        # Verify services were called
        assert mock_module_service.get_all_modules.called
        assert mock_content_service.search_content.called