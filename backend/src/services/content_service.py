from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from src.models.textbook_content import TextbookContent, TextbookContentCreate
import uuid
from datetime import datetime
from src.services.qdrant_client import qdrant_service
from src.services.embedding_service import embedding_service


class ContentService:
    def __init__(self, db: Session):
        self.db = db

    def create_content(self, content_data: TextbookContentCreate) -> TextbookContent:
        """Create a new textbook content entry"""
        # In a real implementation, this would create a database entry
        # For now, we'll just return a content object
        content = TextbookContent(
            id=str(uuid.uuid4()),
            title=content_data.title,
            module=content_data.module,
            chapter=content_data.chapter,
            content=content_data.content,
            type=content_data.type,
            content_metadata=content_data.content_metadata,
            source_path=content_data.source_path,
            version=content_data.version,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        
        # Chunk the content and add to Qdrant
        self._index_content(content)
        
        return content

    def _index_content(self, content: TextbookContent):
        """Index content in Qdrant for RAG functionality"""
        # Split content into chunks
        chunks = self._chunk_content(content.content, content.id)
        
        # Generate embeddings for chunks
        texts = [chunk["chunk_text"] for chunk in chunks]
        embeddings = embedding_service.get_embeddings(texts)
        
        # Add to Qdrant
        qdrant_service.add_content_chunks(chunks, embeddings)

    def _chunk_content(self, content_text: str, content_id: str) -> List[Dict[str, Any]]:
        """Split content into searchable chunks"""
        # Simple chunking strategy - split by paragraphs with overlap
        paragraphs = content_text.split('\n\n')
        chunks = []
        chunk_size = 500  # characters per chunk
        overlap = 50  # character overlap
        
        current_chunk = ""
        chunk_num = 0
        
        for paragraph in paragraphs:
            if len(current_chunk + paragraph) < chunk_size:
                current_chunk += paragraph + "\n\n"
            else:
                # Save current chunk
                if current_chunk.strip():
                    chunks.append({
                        "content_id": content_id,
                        "chunk_text": current_chunk.strip(),
                        "module": "Module 1",  # This would come from content object
                        "chapter": "Chapter 1",  # This would come from content object
                        "source_path": "/path/to/source",  # This would come from content object
                        "metadata": {}
                    })
                
                # Start new chunk with overlap
                words = current_chunk.split()
                overlap_words = words[-overlap:] if len(words) > overlap else words
                current_chunk = " ".join(overlap_words) + " " + paragraph + "\n\n"
        
        # Add final chunk if it has content
        if current_chunk.strip():
            chunks.append({
                "content_id": content_id,
                "chunk_text": current_chunk.strip(),
                "module": "Module 1",
                "chapter": "Chapter 1", 
                "source_path": "/path/to/source",
                "metadata": {}
            })
        
        return chunks

    def search_content(self, query: str) -> List[dict]:
        """Search for content using vector search"""
        # Get embedding for the query
        try:
            query_embedding = embedding_service.get_single_embedding(query)
        except Exception:
            # If embedding service fails, return mock results
            return self._get_mock_search_results(query)
        
        # Search in Qdrant
        try:
            search_results = qdrant_service.search_content(query_embedding, limit=10)
        except Exception:
            # If Qdrant search fails, return mock results
            return self._get_mock_search_results(query)
        
        # Format results
        formatted_results = []
        for result in search_results:
            payload = result.get("payload", {})
            formatted_results.append({
                "id": payload.get("content_id", ""),
                "title": payload.get("chapter", "Untitled"),
                "url": f"/docs/{payload.get('module', 'general')}/{payload.get('chapter', '').replace(' ', '-').lower()}",
                "excerpt": payload.get("chunk_text", "")[:200] + "..." if len(payload.get("chunk_text", "")) > 200 else payload.get("chunk_text", ""),
                "module": payload.get("module", ""),
                "score": result.get("score", 0.0)
            })
        
        return formatted_results

    def _get_mock_search_results(self, query: str) -> List[dict]:
        """Return mock search results when real search fails"""
        # Return relevant responses based on the query
        if "ros" in query.lower() or "ros2" in query.lower():
            return [
                {
                    "id": "mock-ros2-intro",
                    "title": "Introduction to ROS 2",
                    "url": "/docs/module1/intro-to-ros2",
                    "excerpt": "ROS 2 (Robot Operating System 2) is a flexible framework for writing robot software. It provides libraries and tools to help create robot applications. ROS 2 is the next generation of ROS with improved features for security, real-time operation, and multi-robot systems...",
                    "module": "Module 1",
                    "score": 0.9
                },
                {
                    "id": "mock-ros2-nodes",
                    "title": "ROS 2 Nodes",
                    "url": "/docs/module1/ros2-nodes",
                    "excerpt": "In ROS 2, processes that are performing computation are called nodes. A single robot control system usually involves multiple nodes. For example, one node might control a laser range finder, another might subscribe to the laser data...",
                    "module": "Module 1", 
                    "score": 0.8
                }
            ]
        elif "ai" in query.lower() or "robot" in query.lower():
            return [
                {
                    "id": "mock-ai-robotics-intro",
                    "title": "AI in Robotics",
                    "url": "/docs/module3/ai-robotics-intro",
                    "excerpt": "AI in robotics involves applying artificial intelligence techniques to enable robots to perceive, reason, plan, and act in complex environments. This includes areas like computer vision, natural language processing, and machine learning...",
                    "module": "Module 3",
                    "score": 0.9
                }
            ]
        elif "navigation" in query.lower():
            return [
                {
                    "id": "mock-navigation-intro",
                    "title": "Navigation in ROS 2",
                    "url": "/docs/module2/navigation",
                    "excerpt": "Navigation in ROS 2 is handled by the Navigation2 stack, which provides a complete solution for robot path planning and execution. The stack includes components for localization, path planning, and obstacle avoidance...",
                    "module": "Module 2",
                    "score": 0.85
                }
            ]
        else:
            # Generic response for other queries
            return [
                {
                    "id": "mock-general-intro",
                    "title": "AI-Native Textbook Introduction",
                    "url": "/docs/intro",
                    "excerpt": "Welcome to the AI-native Textbook on Physical AI & Humanoid Robotics. This interactive textbook provides comprehensive coverage of modern robotics concepts with hands-on learning experiences powered by cutting-edge AI technology...",
                    "module": "Introduction",
                    "score": 0.7
                },
                {
                    "id": "mock-robotics-fundamentals",
                    "title": "Robotics Fundamentals",
                    "url": "/docs/module1/fundamentals",
                    "excerpt": "Robotics is an interdisciplinary branch of engineering and science that includes mechanical engineering, electrical engineering, computer science, and others. Robotics deals with the design, construction, operation, and use of robots...",
                    "module": "Module 1",
                    "score": 0.65
                }
            ]

    def get_content_by_module(self, module: str) -> List[TextbookContent]:
        """Get all content for a specific module"""
        # In a real implementation, this would query the database
        # For now, return empty list or mock data
        return []

    def get_content_by_id(self, content_id: str) -> Optional[TextbookContent]:
        """Get content by its ID"""
        # In a real implementation, this would query the database
        # For now, return None or mock data
        return None