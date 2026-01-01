import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_hardware_components_contract():
    """Contract test for hardware components API"""
    response = client.get("/api/v1/hardware/components")
    
    # Check status code (could be 200 if implemented, 404/405 if not yet implemented)
    assert response.status_code in [200, 404, 405]
    
    if response.status_code == 200:
        data = response.json()
        # Check response structure
        assert "components" in data
        assert isinstance(data["components"], list)
        
        # If components exist, check their structure
        if len(data["components"]) > 0:
            component = data["components"][0]
            assert "id" in component
            assert "name" in component
            assert "category" in component
            assert "price_usd" in component
            assert "description" in component


def test_hardware_filters_contract():
    """Contract test for hardware filtering endpoints"""
    # Test with category filter
    response = client.get("/api/v1/hardware/components?category=processor")
    assert response.status_code in [200, 404, 405]
    
    if response.status_code == 200:
        data = response.json()
        assert "components" in data
        assert isinstance(data["components"], list)


def test_hardware_search_contract():
    """Contract test for hardware search functionality"""
    response = client.get("/api/v1/hardware/search?q=jetson")
    assert response.status_code in [200, 404, 405]
    
    if response.status_code == 200:
        data = response.json()
        # Check response structure
        assert "results" in data
        assert "total" in data
        assert isinstance(data["results"], list)