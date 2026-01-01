import os
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

# Try to import and use the real Qdrant client, fall back to mock if unavailable
try:
    from qdrant_client import QdrantClient
    from qdrant_client.http import models

    class QdrantService:
        def __init__(self):
            self.client = QdrantClient(
                url=os.getenv("QDRANT_URL"),
                api_key=os.getenv("QDRANT_API_KEY"),
                prefer_grpc=True
            )
            self.collection_name = os.getenv("QDRANT_COLLECTION_NAME", "textbook_content")
            self._ensure_collection_exists()

        def _ensure_collection_exists(self):
            """Ensure the collection exists with proper configuration"""
            try:
                # Check if collection exists
                self.client.get_collection(self.collection_name)
            except Exception as e:
                print(f"Warning: Could not connect to Qdrant or collection doesn't exist: {e}")
                # Create the collection if it doesn't exist
                try:
                    # Get a sample embedding to determine the correct size
                    # Import embedding service here to avoid circular import
                    from src.services.embedding_service import embedding_service
                    sample_text = ["sample text for dimension detection"]

                    # Try to get a sample embedding, but handle the case where API keys are invalid
                    try:
                        sample_embedding = embedding_service.get_embeddings(sample_text)
                        vector_size = len(sample_embedding[0]) if sample_embedding else 1024  # Default fallback
                    except Exception as embed_error:
                        print(f"Could not get sample embedding: {embed_error}, using default size 1024")
                        vector_size = 1024  # Default fallback

                    self.client.create_collection(
                        collection_name=self.collection_name,
                        vectors_config=models.VectorParams(size=vector_size, distance=models.Distance.COSINE)
                    )
                    print(f"Created collection: {self.collection_name} with vector size: {vector_size}")
                except Exception as create_error:
                    print(f"Error creating collection: {create_error}")
                    # In a real implementation, we would handle this differently
                    # For now, we'll just print a warning and continue
                    # Use default vector size if we can't determine it
                    try:
                        self.client.create_collection(
                            collection_name=self.collection_name,
                            vectors_config=models.VectorParams(size=1024, distance=models.Distance.COSINE)
                        )
                        print(f"Created collection: {self.collection_name} with default vector size: 1024")
                    except Exception as fallback_error:
                        print(f"Fallback collection creation also failed: {fallback_error}")
                        # If real Qdrant is not available, fall back to mock
                        raise Exception("Real Qdrant not available, falling back to mock")

        def add_content_chunks(self, chunks: List[Dict[str, Any]], vectors: List[List[float]]):
            """Add content chunks with their embeddings to the collection"""
            points = []
            for i, (chunk, vector) in enumerate(zip(chunks, vectors)):
                points.append(
                    models.PointStruct(
                        id=i,
                        vector=vector,
                        payload={
                            "content_id": chunk.get("content_id", ""),
                            "chunk_text": chunk.get("chunk_text", ""),
                            "module": chunk.get("module", ""),
                            "chapter": chunk.get("chapter", ""),
                            "source_path": chunk.get("source_path", ""),
                            "metadata": chunk.get("metadata", {})
                        }
                    )
                )

            self.client.upsert(
                collection_name=self.collection_name,
                points=points
            )

        def search_content(self, query_vector: List[float], query_text: str = "", limit: int = 10) -> List[Dict[str, Any]]:
            """Search for content based on query vector"""
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_vector,
                limit=limit
            )

            return [
                {
                    "id": result.id,
                    "payload": result.payload,
                    "score": result.score
                }
                for result in results
            ]

        def delete_content_by_id(self, content_id: str):
            """Delete content chunks by content ID"""
            self.client.delete(
                collection_name=self.collection_name,
                points_selector=models.FilterSelector(
                    filter=models.Filter(
                        must=[
                            models.FieldCondition(
                                key="content_id",
                                match=models.MatchValue(value=content_id)
                            )
                        ]
                    )
                )
            )

        def get_all_content(self, limit: int = 1000) -> List[Dict[str, Any]]:
            """Get all content from the collection (up to limit)"""
            results = self.client.scroll(
                collection_name=self.collection_name,
                limit=limit
            )

            return [
                {
                    "id": point.id,
                    "payload": point.payload
                }
                for point in results[0]
            ]

    # Try to create a real Qdrant service instance
    try:
        qdrant_service = QdrantService()
        print("Using real QdrantService")
    except Exception as e:
        print(f"Real Qdrant not available: {e}, falling back to mock service")
        from src.services.mock_qdrant_client import mock_qdrant_service as qdrant_service

except ImportError:
    # If qdrant_client is not available, use mock
    print("Qdrant client library not available, using mock service")
    from src.services.mock_qdrant_client import mock_qdrant_service as qdrant_service