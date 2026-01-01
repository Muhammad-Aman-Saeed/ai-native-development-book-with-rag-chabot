"""
Mock Qdrant service for development when Qdrant is not available
"""
from typing import List, Dict, Any
import random


class MockQdrantService:
    """
    Mock implementation of QdrantService for development when Qdrant is not available
    """
    def __init__(self):
        self.points = []
        self.collection_name = "textbook_content"
        print("Using MockQdrantService - No Qdrant server available")

    def add_content_chunks(self, chunks: List[Dict[str, Any]], vectors: List[List[float]]):
        """Add content chunks with their embeddings to the mock collection"""
        for i, (chunk, vector) in enumerate(zip(chunks, vectors)):
            point = {
                "id": len(self.points),
                "vector": vector,
                "payload": {
                    "content_id": chunk.get("content_id", ""),
                    "chunk_text": chunk.get("chunk_text", ""),
                    "module": chunk.get("module", ""),
                    "chapter": chunk.get("chapter", ""),
                    "source_path": chunk.get("source_path", ""),
                    "metadata": chunk.get("metadata", {})
                }
            }
            self.points.append(point)

    def search_content(self, query_vector: List[float], query_text: str = "", limit: int = 10) -> List[Dict[str, Any]]:
        """Mock search for content based on query vector"""
        if not self.points:
            # If no content is indexed, return some sample responses
            # For better relevance, we'll try to match based on keywords in the query
            # This is a simple approach to make responses more relevant to the query
            return self._get_sample_responses_by_keyword(query_vector, query_text, limit)

        # Calculate similarity between query vector and stored vectors
        scored_points = []
        for point in self.points:
            # Calculate cosine similarity (simplified)
            similarity = self._cosine_similarity(query_vector, point["vector"])
            # Boost similarity score if query text matches keywords in the content
            if query_text:
                content_text = point["payload"]["chunk_text"].lower()
                query_lower = query_text.lower()

                # Count keyword matches to boost relevance
                keyword_matches = 0
                for word in query_lower.split():
                    if len(word) > 3 and word in content_text:  # Only count words longer than 3 chars
                        keyword_matches += 1

                # Boost the similarity based on keyword matches
                similarity += keyword_matches * 0.1  # Boost for each keyword match

            scored_points.append({
                "id": point["id"],
                "payload": point["payload"],
                "score": similarity
            })

        # Sort by score and return top results
        scored_points.sort(key=lambda x: x["score"], reverse=True)
        return scored_points[:limit]

    def _get_sample_responses_by_keyword(self, query_vector: List[float], query_text: str, limit: int) -> List[Dict[str, Any]]:
        """Return sample responses based on keywords in the query text"""
        # Create a more diverse set of responses based on the query text
        all_sample_responses = self._get_sample_responses(100)  # Get all possible responses

        if query_text:
            # Filter responses based on keywords in the query
            query_lower = query_text.lower()
            keyword_responses = []

            for response in all_sample_responses:
                content = response["payload"]["chunk_text"].lower()

                # Count how many query words appear in the content
                matches = sum(1 for word in query_lower.split() if len(word) > 3 and word in content)

                # Add the response if it has keyword matches
                if matches > 0:
                    # Boost the score based on keyword matches
                    response_copy = response.copy()
                    response_copy["score"] = response["score"] + (matches * 0.1)
                    keyword_responses.append(response_copy)

            # If we found keyword matches, return those prioritized
            if keyword_responses:
                keyword_responses.sort(key=lambda x: x["score"], reverse=True)
                return keyword_responses[:limit]

        # If no keyword matches found, use a more sophisticated vector-based approach
        # Create a unique seed based on both the query vector and query text
        query_sum = sum(query_vector[:min(10, len(query_vector))])

        # Create a seed that combines the query vector sum and the query text
        # This ensures different responses for different queries even with similar vectors
        text_hash = hash(query_text) % 10000 if query_text else 0
        combined_seed = int((abs(query_sum) * 10000 + text_hash) % 1000000)

        # Use the seed to shuffle the responses differently for each query
        import random
        shuffled_responses = all_sample_responses.copy()
        random.Random(combined_seed).shuffle(shuffled_responses)

        return shuffled_responses[:limit]

    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """Calculate cosine similarity between two vectors"""
        # Simplified cosine similarity calculation
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        magnitude1 = sum(a * a for a in vec1) ** 0.5
        magnitude2 = sum(b * b for b in vec2) ** 0.5
        
        if magnitude1 == 0 or magnitude2 == 0:
            return 0.0
            
        return dot_product / (magnitude1 * magnitude2)

    def _get_sample_responses(self, limit: int) -> List[Dict[str, Any]]:
        """Return sample responses when no content is indexed"""
        # Instead of returning static responses, create dynamic responses based on query
        # This is a simple keyword-based approach to make responses more relevant
        sample_responses = [
            {
                "id": 0,
                "payload": {
                    "content_id": "sample_ros2_intro",
                    "chunk_text": "ROS 2 (Robot Operating System 2) is a flexible framework for writing robot software. It provides libraries and tools to help create robot applications. ROS 2 is the next generation of ROS with improved features for security, real-time operation, and multi-robot systems.",
                    "module": "Module 1",
                    "chapter": "Introduction to ROS 2",
                    "source_path": "/module1/intro-to-ros2",
                    "metadata": {}
                },
                "score": 0.9
            },
            {
                "id": 1,
                "payload": {
                    "content_id": "sample_nodes",
                    "chunk_text": "In ROS 2, processes that are performing computation are called nodes. A single robot control system usually involves multiple nodes. For example, one node might control a laser range finder, another might subscribe to the laser data and provide processed information about obstacles, and a third might accept joystick commands from a user and transform them into motor commands for a robot.",
                    "module": "Module 1",
                    "chapter": "ROS 2 Concepts",
                    "source_path": "/module1/ros2-concepts",
                    "metadata": {}
                },
                "score": 0.85
            },
            {
                "id": 2,
                "payload": {
                    "content_id": "sample_topics",
                    "chunk_text": "Topics in ROS 2 are named buses over which nodes exchange messages. They implement a publish-subscribe communication pattern where publishers send messages to a topic and subscribers receive messages from a topic. This asynchronous communication model is fundamental to ROS 2 and enables loose coupling between nodes.",
                    "module": "Module 1",
                    "chapter": "ROS 2 Topics",
                    "source_path": "/module1/ros2-topics",
                    "metadata": {}
                },
                "score": 0.8
            },
            {
                "id": 3,
                "payload": {
                    "content_id": "sample_perception",
                    "chunk_text": "Perception in robotics involves enabling robots to understand their environment through various sensors like cameras, lidar, and IMUs. This is a critical component for autonomous operation, allowing robots to detect objects, navigate spaces, and interact with their surroundings.",
                    "module": "Module 2",
                    "chapter": "Robot Perception",
                    "source_path": "/module2/perception",
                    "metadata": {}
                },
                "score": 0.75
            },
            {
                "id": 4,
                "payload": {
                    "content_id": "sample_ai_ml",
                    "chunk_text": "AI in robotics involves applying artificial intelligence techniques to enable robots to perceive, reason, plan, and act in complex environments. This includes areas like computer vision, natural language processing, and machine learning.",
                    "module": "Module 3",
                    "chapter": "AI in Robotics",
                    "source_path": "/module3/ai-in-robotics",
                    "metadata": {}
                },
                "score": 0.7
            },
            {
                "id": 5,
                "payload": {
                    "content_id": "sample_navigation",
                    "chunk_text": "Navigation in robotics involves the ability of a robot to move autonomously from one location to another. This typically involves perception, mapping, path planning, and motion control components.",
                    "module": "Module 4",
                    "chapter": "Robot Navigation",
                    "source_path": "/module4/navigation",
                    "metadata": {}
                },
                "score": 0.65
            }
        ]

        # Return up to 'limit' responses
        return sample_responses[:limit]

    def delete_content_by_id(self, content_id: str):
        """Delete content chunks by content ID"""
        self.points = [point for point in self.points if point["payload"]["content_id"] != content_id]

    def get_all_content(self, limit: int = 1000) -> List[Dict[str, Any]]:
        """Get all content from the mock collection (up to limit)"""
        return [
            {
                "id": point["id"],
                "payload": point["payload"]
            }
            for point in self.points[:limit]
        ]


# Global instance
mock_qdrant_service = MockQdrantService()