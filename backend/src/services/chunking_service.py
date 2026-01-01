import re
from typing import List, Dict, Any
from src.models.content_chunk import ContentChunkCreate


class ChunkingService:
    def __init__(self, max_chunk_size: int = 1000, overlap: int = 100):
        self.max_chunk_size = max_chunk_size
        self.overlap = overlap

    def chunk_text(self, text: str, content_id: str, metadata: Dict[str, Any] = None) -> List[ContentChunkCreate]:
        """
        Split text into overlapping chunks with metadata
        """
        if not metadata:
            metadata = {}
        
        if len(text) <= self.max_chunk_size:
            return [ContentChunkCreate(
                content_id=content_id,
                chunk_text=text,
                chunk_metadata=metadata,
                char_start=0,
                char_end=len(text),
                token_count=self._estimate_token_count(text)
            )]
        
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + self.max_chunk_size
            
            # If this is not the last chunk, try to break at a sentence boundary
            if end < len(text):
                # Look for a sentence boundary near the end
                snippet = text[start:end]
                last_period = snippet.rfind('.')
                last_exclamation = snippet.rfind('!')
                last_question = snippet.rfind('?')
                last_space = snippet.rfind(' ')
                
                # Choose the best break point
                break_points = [bp for bp in [last_period, last_exclamation, last_question, last_space] if bp != -1]
                if break_points:
                    optimal_break = max(break_points)
                    # Make sure we're not cutting too short
                    if optimal_break > self.max_chunk_size // 2:
                        end = start + optimal_break + 1  # Include the punctuation
            
            chunk_text = text[start:end]
            chunks.append(
                ContentChunkCreate(
                    content_id=content_id,
                    chunk_text=chunk_text,
                    chunk_metadata=metadata,
                    char_start=start,
                    char_end=end,
                    token_count=self._estimate_token_count(chunk_text)
                )
            )
            
            start = end - self.overlap if end - self.overlap > start else end  # Prevent infinite loop
        
        return chunks

    def _estimate_token_count(self, text: str) -> int:
        """
        Estimate token count (rough approximation: 1 token ~ 4 characters)
        """
        # This is a rough estimation; for more accurate count, use tiktoken or similar
        return max(1, len(text) // 4)

    def chunk_content(self, content: str, content_id: str, module: str, chapter: str, 
                     source_path: str, metadata: Dict[str, Any] = None) -> List[ContentChunkCreate]:
        """
        Chunk content with additional metadata
        """
        if not metadata:
            metadata = {}
        
        # Add content-specific metadata
        chunk_metadata = {
            **metadata,
            "module": module,
            "chapter": chapter,
            "source_path": source_path
        }
        
        return self.chunk_text(content, content_id, chunk_metadata)