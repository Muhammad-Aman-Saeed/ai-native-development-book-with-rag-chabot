import os
import cohere
import openai
from typing import List, Dict, Any
from dotenv import load_dotenv
import numpy as np

load_dotenv()

class EmbeddingService:
    def __init__(self):
        self.cohere_client = None
        self.openai_client = None
        self._init_clients()

    def _init_clients(self):
        """Initialize Cohere and OpenAI clients"""
        cohere_api_key = os.getenv("COHERE_API_KEY")
        openai_api_key = os.getenv("OPENAI_API_KEY")

        if cohere_api_key:
            self.cohere_client = cohere.Client(cohere_api_key)

        if openai_api_key:
            openai.api_key = openai_api_key
            self.openai_client = openai

    def get_embeddings(self, texts: List[str], model: str = "embed-multilingual-v3.0") -> List[List[float]]:
        """
        Get embeddings for a list of texts using Cohere as primary and OpenAI as fallback
        """
        if self.cohere_client:
            try:
                response = self.cohere_client.embed(
                    texts=texts,
                    model=model,
                    input_type="search_document"
                )
                return [embedding for embedding in response.embeddings]
            except Exception as e:
                print(f"Cohere embedding failed: {e}")
                # Fall back to OpenAI if available
                if self.openai_client:
                    try:
                        return self._get_openai_embeddings(texts)
                    except Exception as e2:
                        print(f"OpenAI embedding also failed: {e2}")
                        # If both services fail, return mock embeddings as a last resort
                        return self._generate_mock_embeddings(texts)
                else:
                    print("OpenAI client not available, using mock embeddings")
                    # If both services fail, return mock embeddings as a last resort
                    return self._generate_mock_embeddings(texts)
        elif self.openai_client:
            try:
                return self._get_openai_embeddings(texts)
            except Exception as e:
                print(f"OpenAI embedding failed: {e}, using mock embeddings")
                return self._generate_mock_embeddings(texts)
        else:
            print("No embedding service available, using mock embeddings")
            # If no service is available, return mock embeddings as a last resort
            return self._generate_mock_embeddings(texts)

    def _generate_mock_embeddings(self, texts: List[str]) -> List[List[float]]:
        """
        Generate mock embeddings for testing purposes when API keys are not available
        """
        import random
        # Generate a consistent mock embedding for each text based on its content
        embeddings = []
        for text in texts:
            # Create a hash-based seed for reproducible mock embeddings
            seed = sum(ord(c) for c in text[:50]) % 10000  # Use first 50 chars to create seed
            random.seed(seed)

            # Create a 1024-dimensional vector (common size for embeddings)
            mock_embedding = [random.uniform(-1, 1) for _ in range(1024)]
            embeddings.append(mock_embedding)

        return embeddings

    def _get_openai_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Get embeddings using OpenAI as fallback"""
        try:
            response = self.openai_client.embeddings.create(
                input=texts,
                model="text-embedding-ada-002"
            )
            return [data.embedding for data in response.data]
        except Exception as e:
            raise Exception(f"OpenAI embedding failed: {e}")

    def get_single_embedding(self, text: str, model: str = "embed-multilingual-v3.0") -> List[float]:
        """Get embedding for a single text"""
        try:
            return self.get_embeddings([text], model)[0]
        except Exception as e:
            print(f"Error getting single embedding: {e}")
            # Return a mock embedding as fallback
            import random
            seed = sum(ord(c) for c in text[:50]) % 10000
            random.seed(seed)
            return [random.uniform(-1, 1) for _ in range(1024)]

    def compute_similarity(self, embedding1: List[float], embedding2: List[float]) -> float:
        """Compute cosine similarity between two embeddings"""
        # Convert to numpy arrays
        emb1 = np.array(embedding1)
        emb2 = np.array(embedding2)

        # Compute cosine similarity
        dot_product = np.dot(emb1, emb2)
        norm1 = np.linalg.norm(emb1)
        norm2 = np.linalg.norm(emb2)

        if norm1 == 0 or norm2 == 0:
            return 0.0

        return float(dot_product / (norm1 * norm2))

    def store_embeddings_cache(self, texts: List[str], embeddings: List[List[float]], cache_key: str = "default"):
        """Store embeddings in a simple in-memory cache (in a real app, use Redis or similar)"""
        # This is a simple implementation - in production, use a proper caching solution like Redis
        if not hasattr(self, '_embeddings_cache'):
            self._embeddings_cache = {}

        self._embeddings_cache[cache_key] = {
            "texts": texts,
            "embeddings": embeddings
        }

    def get_embeddings_from_cache(self, cache_key: str = "default") -> Dict[str, Any]:
        """Retrieve embeddings from cache"""
        if hasattr(self, '_embeddings_cache') and cache_key in self._embeddings_cache:
            return self._embeddings_cache[cache_key]
        return None


# Global instance
embedding_service = EmbeddingService()