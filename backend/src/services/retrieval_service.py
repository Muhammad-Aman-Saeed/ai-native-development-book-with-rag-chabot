from typing import List, Dict, Any
from src.services.embedding_service import embedding_service
from src.services.qdrant_client import qdrant_service


class RetrievalService:
    def __init__(self, top_k: int = 5, threshold: float = 0.5):
        self.top_k = top_k
        self.threshold = threshold

    def retrieve_relevant_chunks(self, query: str, filter_conditions: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """
        Retrieve relevant content chunks based on the query
        """
        # Generate embedding for the query
        query_embedding = embedding_service.get_single_embedding(query)
        
        # Search in Qdrant
        search_results = qdrant_service.search_content(
            query_embedding, 
            limit=self.top_k
        )
        
        # Filter results based on similarity threshold
        filtered_results = [
            result for result in search_results 
            if result.get("score", 0) >= self.threshold
        ]
        
        # Format results
        formatted_results = []
        for result in filtered_results:
            payload = result["payload"]
            formatted_results.append({
                "id": result["id"],
                "content": payload.get("chunk_text", ""),
                "source": {
                    "content_id": payload.get("content_id", ""),
                    "module": payload.get("module", ""),
                    "chapter": payload.get("chapter", ""),
                    "source_path": payload.get("source_path", "")
                },
                "metadata": payload.get("metadata", {}),
                "similarity_score": result["score"]
            })
        
        return formatted_results

    def retrieve_for_selected_text(self, selected_text: str) -> List[Dict[str, Any]]:
        """
        Retrieve relevant content specifically for selected text
        """
        return self.retrieve_relevant_chunks(selected_text)

    def retrieve_with_context(self, query: str, context_window: int = 2) -> List[Dict[str, Any]]:
        """
        Retrieve relevant chunks with additional context from surrounding content
        """
        # For now, just return the standard retrieval
        # In a more advanced implementation, we would retrieve adjacent chunks
        return self.retrieve_relevant_chunks(query)

    def rerank_results(self, query: str, results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Rerank results based on relevance to the query
        """
        # For now, just return the results as is
        # In a more advanced implementation, we would use a cross-encoder for reranking
        return results