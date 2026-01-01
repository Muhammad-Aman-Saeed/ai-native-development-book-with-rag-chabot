import pytest
from fastapi.testclient import TestClient
from src.main import app
from unittest.mock import patch, MagicMock

client = TestClient(app)

def test_rag_functionality_integration():
    """Integration test for RAG functionality"""
    
    # Test the full RAG flow: query -> embedding -> retrieval -> response generation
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
                    "chunk_text": "ROS 2 is a set of software libraries and tools that help you build robot applications.",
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
        mock_response.choices[0].message = {'content': 'ROS 2 is a framework for robotics development.'}
        mock_openai.create.return_value = mock_response
        
        # Make the request
        response = client.post(
            "/api/v1/chat/query",
            json={
                "query": "What is ROS 2?",
                "session_id": "test-session-123"
            }
        )
        
        # Check the response
        assert response.status_code == 200
        data = response.json()
        
        # Verify the response structure
        assert "response" in data
        assert "sources" in data
        assert data["response"] == "ROS 2 is a framework for robotics development."
        
        # Verify sources are included
        assert len(data["sources"]) > 0
        assert data["sources"][0]["id"] == "content-1"


def test_rag_with_context_integration():
    """Integration test for RAG with context"""
    
    with patch('src.services.embedding_service.embedding_service') as mock_embedding, \
         patch('src.services.qdrant_client.qdrant_service') as mock_qdrant, \
         patch('openai.ChatCompletion') as mock_openai:
        
        # Mock embedding service
        mock_embedding.get_single_embedding.return_value = [0.1, 0.2, 0.3]
        
        # Mock Qdrant service with multiple results
        mock_qdrant.search_content.return_value = [
            {
                "id": 1,
                "payload": {
                    "content_id": "content-1",
                    "chunk_text": "ROS 2 is designed for robotics applications.",
                    "module": "Module 1",
                    "chapter": "Introduction",
                    "source_path": "/docs/module1/intro"
                },
                "score": 0.9
            },
            {
                "id": 2,
                "payload": {
                    "content_id": "content-2", 
                    "chunk_text": "It provides tools for building robot applications.",
                    "module": "Module 1",
                    "chapter": "Tools",
                    "source_path": "/docs/module1/tools"
                },
                "score": 0.8
            }
        ]
        
        # Mock OpenAI response
        mock_openai.create.return_value = MagicMock()
        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message = {'content': 'ROS 2 is a framework that provides tools for building robot applications.'}
        mock_openai.create.return_value = mock_response
        
        # Make the request
        response = client.post(
            "/api/v1/chat/query",
            json={
                "query": "What tools does ROS 2 provide?",
                "session_id": "test-session-123"
            }
        )
        
        # Check the response
        assert response.status_code == 200
        data = response.json()
        
        # Verify the response structure
        assert "response" in data
        assert "sources" in data
        assert len(data["sources"]) == 2  # Should have both sources


def test_rag_error_handling():
    """Test RAG functionality with error handling"""
    
    with patch('src.services.embedding_service.embedding_service') as mock_embedding:
        # Mock embedding to raise an error
        mock_embedding.get_single_embedding.side_effect = Exception("Embedding error")
        
        # Make the request
        response = client.post(
            "/api/v1/chat/query",
            json={
                "query": "What is ROS 2?",
                "session_id": "test-session-123"
            }
        )
        
        # Should still return 200 but with an error response
        assert response.status_code == 200
        data = response.json()
        assert "response" in data
        assert "couldn't generate a response" in data["response"].lower()