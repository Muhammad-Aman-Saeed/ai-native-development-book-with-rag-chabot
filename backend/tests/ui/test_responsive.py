import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_api_responsiveness():
    """Test that API endpoints respond quickly"""
    import time
    
    start_time = time.time()
    response = client.get("/api/v1/content/modules")
    end_time = time.time()
    
    # Check that the response is returned in a reasonable time (less than 1 second)
    assert response.status_code == 200
    assert (end_time - start_time) < 1.0, f"API took too long: {end_time - start_time} seconds"


def test_multiple_concurrent_requests():
    """Test that the API can handle multiple requests"""
    import concurrent.futures
    
    def make_request():
        response = client.get("/api/v1/content/modules")
        return response.status_code
    
    # Make 5 concurrent requests
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(make_request) for _ in range(5)]
        results = [future.result() for future in futures]
    
    # All requests should succeed
    for status_code in results:
        assert status_code == 200


def test_search_endpoint_responsiveness():
    """Test that search endpoint responds quickly"""
    import time
    
    start_time = time.time()
    response = client.get("/api/v1/content/search?q=test")
    end_time = time.time()
    
    # Check that the response is returned in a reasonable time (less than 2 seconds)
    assert response.status_code == 200
    assert (end_time - start_time) < 2.0, f"Search API took too long: {end_time - start_time} seconds"


def test_chat_endpoint_responsiveness():
    """Test that chat endpoint responds in a reasonable time (with mocked services)"""
    import time
    from unittest.mock import patch, MagicMock
    
    # Mock the external services to avoid actual API calls
    with patch('src.services.embedding_service.embedding_service') as mock_embedding, \
         patch('src.services.qdrant_client.qdrant_service') as mock_qdrant, \
         patch('openai.ChatCompletion') as mock_openai:
        
        # Mock embedding service
        mock_embedding.get_single_embedding.return_value = [0.1, 0.2, 0.3]
        
        # Mock Qdrant service
        mock_qdrant.search_content.return_value = [
            {
                "id": 1,
                "payload": {
                    "content_id": "content-1",
                    "chunk_text": "Test content for response.",
                    "module": "Module 1",
                    "chapter": "Introduction",
                    "source_path": "/docs/module1/intro"
                },
                "score": 0.9
            }
        ]
        
        # Mock OpenAI response
        mock_openai.create.return_value = MagicMock()
        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message = {'content': 'Test response for performance.'}
        mock_openai.create.return_value = mock_response
        
        start_time = time.time()
        response = client.post(
            "/api/v1/chat/query",
            json={
                "query": "What is test?",
                "session_id": "test-session-resp"
            }
        )
        end_time = time.time()
        
        # Check that the response is returned in a reasonable time (less than 2 seconds)
        assert response.status_code == 200
        assert (end_time - start_time) < 2.0, f"Chat API took too long: {end_time - start_time} seconds"