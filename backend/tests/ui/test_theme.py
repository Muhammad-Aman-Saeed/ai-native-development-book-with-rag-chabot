import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_api_endpoint_consistency():
    """Test that API endpoints work consistently regardless of frontend theme"""
    # Test content endpoints
    response = client.get("/api/v1/content/modules")
    assert response.status_code == 200
    
    data = response.json()
    assert "modules" in data
    assert isinstance(data["modules"], list)


def test_api_with_different_client_headers():
    """Test API responses with different client headers (simulating different themes)"""
    # Test with different user agent headers
    headers = [
        {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"},
        {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X) AppleWebKit/537.36"},
        {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36"}
    ]
    
    for header in headers:
        response = client.get("/api/v1/content/modules", headers=header)
        assert response.status_code == 200, f"Failed with header: {header}"
        
        data = response.json()
        assert "modules" in data
        assert isinstance(data["modules"], list)


def test_api_with_different_accept_headers():
    """Test API responses with different accept headers"""
    headers = [
        {"Accept": "application/json"},
        {"Accept": "application/json, text/plain, */*"},
        {"Accept": "*/*"}
    ]
    
    for header in headers:
        response = client.get("/api/v1/content/modules", headers=header)
        assert response.status_code == 200, f"Failed with accept header: {header}"
        
        data = response.json()
        assert "modules" in data
        assert isinstance(data["modules"], list)


def test_search_endpoint_with_different_params():
    """Test search endpoint with different parameters"""
    test_queries = [
        {"q": "test"},
        {"q": "robotics"},
        {"q": "ROS"},
        {"q": "ai"}
    ]
    
    for query in test_queries:
        response = client.get("/api/v1/content/search", params=query)
        assert response.status_code == 200, f"Failed with query: {query}"
        
        data = response.json()
        assert "results" in data
        assert "total" in data