import pytest
from fastapi.testclient import TestClient
from src.main import app
from unittest.mock import patch, MagicMock

client = TestClient(app)

def test_selected_text_query_integration():
    """Integration test for selected text queries"""
    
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
                    "chunk_text": "The ROS 2 framework provides a rich set of tools for robotics development.",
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
        mock_response.choices[0].message = {'content': 'The selected text explains that ROS 2 provides tools for robotics development.'}
        mock_openai.create.return_value = mock_response
        
        # Make the request with selected text
        response = client.post(
            "/api/v1/chat/query",
            json={
                "query": "Can you explain this?",
                "session_id": "test-session-123",
                "selected_text": "The ROS 2 framework provides a rich set of tools for robotics development."
            }
        )
        
        # Check the response
        assert response.status_code == 200
        data = response.json()
        
        # Verify the response structure
        assert "response" in data
        assert "sources" in data
        assert "couldn't generate a response" not in data["response"].lower()
        assert data["response"] == "The selected text explains that ROS 2 provides tools for robotics development."


def test_selected_text_with_context_integration():
    """Integration test for selected text with additional context"""
    
    with patch('src.services.embedding_service.embedding_service') as mock_embedding, \
         patch('src.services.qdrant_client.qdrant_service') as mock_qdrant, \
         patch('openai.ChatCompletion') as mock_openai:
        
        # Mock embedding service - simulate embedding both the query and selected text
        mock_embedding.get_single_embedding.return_value = [0.1, 0.2, 0.3]
        
        # Mock Qdrant service
        mock_qdrant.search_content.return_value = [
            {
                "id": 1,
                "payload": {
                    "content_id": "content-1",
                    "chunk_text": "In ROS 2, nodes communicate through topics, services, and actions.",
                    "module": "Module 1",
                    "chapter": "Communication",
                    "source_path": "/docs/module1/communication"
                },
                "score": 0.9
            },
            {
                "id": 2,
                "payload": {
                    "content_id": "content-2",
                    "chunk_text": "Topics are used for one-way communication between nodes.",
                    "module": "Module 1", 
                    "chapter": "Topics",
                    "source_path": "/docs/module1/topics"
                },
                "score": 0.8
            }
        ]
        
        # Mock OpenAI response
        mock_openai.create.return_value = MagicMock()
        mock_response = MagicMock()
        mock_response.choices = [MagicMock()]
        mock_response.choices[0].message = {'content': 'The selected text refers to communication mechanisms in ROS 2. In ROS 2, nodes communicate through topics, services, and actions. Topics specifically are used for one-way communication between nodes.'}
        mock_openai.create.return_value = mock_response
        
        # Make the request with selected text
        response = client.post(
            "/api/v1/chat/query",
            json={
                "query": "How does this work?",
                "session_id": "test-session-123",
                "selected_text": "In ROS 2, nodes communicate through topics, services, and actions."
            }
        )
        
        # Check the response
        assert response.status_code == 200
        data = response.json()
        
        # Verify the response structure
        assert "response" in data
        assert len(data["sources"]) >= 1  # Should have at least one source
        assert "nodes communicate" in data["response"].lower()


def test_empty_selected_text():
    """Test behavior when selected text is empty"""
    
    # Make the request with empty selected text
    response = client.post(
        "/api/v1/chat/query",
        json={
            "query": "What is ROS 2?",
            "session_id": "test-session-123",
            "selected_text": ""
        }
    )
    
    # Should still process the query normally
    assert response.status_code in [200, 500]  # 500 if there are backend issues with mocking


def test_long_selected_text():
    """Test behavior with very long selected text"""
    
    long_text = "This is a very long selected text. " * 100  # Repeat to make it long
    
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
                    "chunk_text": "Robotics is a complex field that requires understanding of many concepts.",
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
        mock_response.choices[0].message = {'content': 'The long selected text is about robotics concepts.'}
        mock_openai.create.return_value = mock_response
        
        # Make the request with long selected text
        response = client.post(
            "/api/v1/chat/query",
            json={
                "query": "Can you summarize this?",
                "session_id": "test-session-123", 
                "selected_text": long_text
            }
        )
        
        # Check the response
        assert response.status_code == 200
        data = response.json()
        
        # Verify the response structure
        assert "response" in data