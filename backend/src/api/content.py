from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from src.models.database import get_db
from src.models.module import Module
from src.models.textbook_content import TextbookContentCreate
from src.services.module_service import ModuleService
from src.services.content_service import ContentService
from src.services.chunking_service import ChunkingService
from src.services.embedding_service import embedding_service
from src.services.qdrant_client import qdrant_service
from src.utils.logging import logger

router = APIRouter()

@router.get("/modules", response_model=dict)
async def get_modules(db: Session = Depends(get_db)):
    """Get all available course modules"""
    try:
        logger.info("Fetching all modules", extra={"module": "content_api"})
        module_service = ModuleService(db)
        modules = module_service.get_all_modules()

        return {
            "modules": [module.model_dump() for module in modules]
        }
    except Exception as e:
        logger.error(f"Error in get_modules: {e}", extra={"module": "content_api"})
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{module_id}/pages", response_model=dict)
async def get_module_pages(module_id: str, db: Session = Depends(get_db)):
    """Get all pages within a specific module"""
    try:
        logger.info(f"Fetching pages for module {module_id}", extra={"module": "content_api"})
        content_service = ContentService(db)
        contents = content_service.get_content_by_module(module_id)

        pages = []
        for content in contents:
            pages.append({
                "id": content.id,
                "title": content.title,
                "url": f"/docs/{module_id}/{content.chapter.replace(' ', '-').lower()}",
                "content_type": content.type
            })

        return {
            "pages": pages
        }
    except Exception as e:
        logger.error(f"Error in get_module_pages for module {module_id}: {e}", extra={"module": "content_api"})
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/search", response_model=dict)
async def search_content(q: str, limit: int = 10, db: Session = Depends(get_db)):
    """Search for content across all modules"""
    try:
        logger.info(f"Searching content for query: {q}", extra={"module": "content_api"})
        content_service = ContentService(db)
        results = content_service.search_content(q)

        # Limit results if needed
        limited_results = results[:limit]

        return {
            "results": limited_results,
            "total": len(results)
        }
    except Exception as e:
        logger.error(f"Error in search_content for query {q}: {e}", extra={"module": "content_api"})
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/index", response_model=dict)
async def index_content(content_data: TextbookContentCreate, db: Session = Depends(get_db)):
    """Index textbook content for RAG functionality"""
    try:
        logger.info(f"Indexing content: {content_data.title}", extra={"module": "content_api"})

        # Create the content in the database
        content_service = ContentService(db)
        created_content = content_service.create_content(content_data)

        # Chunk the content
        chunking_service = ChunkingService()
        chunks = chunking_service.create_content_chunks(
            content_text=content_data.content,
            content_id=created_content.id,
            module=content_data.module,
            chapter=content_data.chapter,
            source_path=content_data.source_path,
            metadata=content_data.metadata
        )

        # Generate embeddings for the chunks
        texts_to_embed = [chunk.chunk_text for chunk in chunks]
        embeddings = embedding_service.get_embeddings(texts_to_embed)

        # Prepare chunks for Qdrant
        qdrant_chunks = []
        for chunk in chunks:
            qdrant_chunks.append({
                'content_id': chunk.content_id,
                'chunk_text': chunk.chunk_text,
                'module': content_data.module,
                'chapter': content_data.chapter,
                'source_path': content_data.source_path,
                'metadata': chunk.metadata
            })

        # Store in Qdrant
        qdrant_service.add_content_chunks(qdrant_chunks, embeddings)

        return {
            "status": "success",
            "indexed_chunks": len(chunks),
            "content_id": created_content.id,
        }
    except Exception as e:
        logger.error(f"Error in index_content for {content_data.title}: {e}", extra={"module": "content_api"})
        raise HTTPException(status_code=500, detail=str(e))