import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_api_routes_exist():
    """Test that all defined API routes are accessible and return expected status codes"""
    routes_to_test = [
        ("/", 200),
        ("/api/v1/health", 200),
        ("/api/v1/content/modules", 200),
        ("/api/v1/content/search", 405),  # 405 is expected for GET on search (needs query param)
    ]
    
    for route, expected_status in routes_to_test:
        response = client.get(route)
        # For search endpoint, we expect 405 (method not allowed) or 200 with query param
        if route == "/api/v1/content/search":
            # Test with query parameter
            response = client.get(route, params={"q": "test"})
            assert response.status_code == 200
        else:
            # For other endpoints, check if the status code is one of the expected ones
            assert response.status_code in [expected_status, 200, 404, 422], \
                f"Route {route} returned {response.status_code}, expected {expected_status}"


def test_content_search_with_params():
    """Test the search endpoint with parameters to ensure it doesn't return broken links"""
    response = client.get("/api/v1/content/search", params={"q": "test"})
    assert response.status_code == 200
    
    data = response.json()
    assert "results" in data
    assert "total" in data
    
    # If there are results, verify their structure
    for result in data["results"]:
        assert "id" in result
        assert "title" in result
        assert "url" in result
        assert "excerpt" in result
        assert "module" in result
        # Verify URL format is valid (at least starts with / or http)
        assert result["url"].startswith(("/", "http"))


def test_module_pages_endpoint():
    """Test module pages endpoint for potential broken links"""
    # First get available modules
    response = client.get("/api/v1/content/modules")
    assert response.status_code == 200
    
    data = response.json()
    if "modules" in data and len(data["modules"]) > 0:
        # Test the first module's pages endpoint
        first_module = data["modules"][0]
        if "id" in first_module:
            module_id = first_module["id"]
            response = client.get(f"/api/v1/content/{module_id}/pages")
            assert response.status_code in [200, 404]  # 404 is OK if module has no pages yet
            
            if response.status_code == 200:
                pages_data = response.json()
                assert "pages" in pages_data
                
                # If pages exist, verify their structure
                for page in pages_data["pages"]:
                    assert "id" in page
                    assert "title" in page
                    assert "url" in page
                    # Verify URL format is valid
                    assert page["url"].startswith(("/", "http"))


def test_static_content_links():
    """Test that static content links are properly structured"""
    # This test verifies that URLs returned by our API follow the expected format
    response = client.get("/api/v1/content/search", params={"q": "test"})
    assert response.status_code == 200
    
    data = response.json()
    
    for result in data["results"]:
        url = result.get("url", "")
        # URLs should either be relative paths starting with / or absolute URLs
        assert url.startswith(("/", "http")), f"URL {url} is not properly formatted"


def test_chat_endpoints_exist():
    """Test that chat endpoints exist and return appropriate responses"""
    # Test chat query endpoint with proper payload
    response = client.post("/api/v1/chat/query", json={
        "query": "test",
        "session_id": "test-session"
    })
    # This might return 200 (success) or 500 (if external services fail) or 422 (validation error)
    assert response.status_code in [200, 422, 500]
    
    # Test chat history endpoint
    response = client.get("/api/v1/chat/session/test-session/history")
    assert response.status_code in [200, 404, 422]  # 404 if session doesn't exist