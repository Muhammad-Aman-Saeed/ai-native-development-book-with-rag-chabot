#!/usr/bin/env python3
"""
Content indexing script for the AI-native textbook.
This script processes MDX files and indexes them for the RAG system.
"""
import os
import sys
import argparse
from pathlib import Path
import re
from typing import List, Dict, Any
from dotenv import load_dotenv

# Add the src directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.models.database import engine, Base, TextbookContentDB, ContentChunkDB
from src.services.embedding_service import embedding_service
from src.services.qdrant_client import qdrant_service
from src.services.chunking_service import ChunkingService
import uuid
from datetime import datetime
from sqlalchemy.orm import sessionmaker

load_dotenv()

def extract_content_metadata(file_path: Path) -> Dict[str, Any]:
    """
    Extract metadata from the MDX file
    """
    metadata = {
        'title': '',
        'module': '',
        'chapter': '',
        'type': 'text',
        'source_path': str(file_path)
    }
    
    # Extract basic info from file path
    parts = file_path.parts
    for part in parts:
        if 'module' in part.lower():
            metadata['module'] = part
        if 'chapter' in part.lower() or 'lesson' in part.lower():
            metadata['chapter'] = part
    
    # Read the file to extract title from frontmatter or first heading
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
        # Try to extract title from frontmatter
        frontmatter_match = re.search(r'---\s*\n(.*?)\n---', content, re.DOTALL)
        if frontmatter_match:
            frontmatter = frontmatter_match.group(1)
            title_match = re.search(r'title:\s*(.*)', frontmatter)
            if title_match:
                metadata['title'] = title_match.group(1).strip('\'"')
        
        # If no title in frontmatter, try first heading
        if not metadata['title']:
            heading_match = re.search(r'^#\s+(.+)$', content, re.MULTILINE)
            if heading_match:
                metadata['title'] = heading_match.group(1).strip()
        
        # If still no title, use filename
        if not metadata['title']:
            metadata['title'] = file_path.stem.replace('_', ' ').replace('-', ' ').title()
    
    return metadata


def process_mdx_file(file_path: Path) -> Dict[str, Any]:
    """
    Process an MDX file and return content data
    """
    print(f"Processing file: {file_path}")
    
    # Extract metadata
    metadata = extract_content_metadata(file_path)
    
    # Read file content
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove frontmatter if present
    content = re.sub(r'---\s*\n(.*?)\n---', '', content, count=1, flags=re.DOTALL)
    
    # Return content data
    content_data = {
        'id': str(uuid.uuid4()),
        'title': metadata['title'],
        'module': metadata['module'] or 'unknown_module',
        'chapter': metadata['chapter'] or 'unknown_chapter',
        'content': content,
        'type': metadata['type'],
        'metadata': metadata,
        'source_path': metadata['source_path'],
        'version': '1.0.0'
    }
    
    return content_data


def index_single_content(content_data: Dict[str, Any]):
    """
    Index a single piece of content
    """
    Session = sessionmaker(bind=engine)
    session = Session()
    
    try:
        # Create the content in the database
        from src.models.textbook_content import TextbookContentCreate
        from src.models.database import TextbookContentDB
        
        db_content = TextbookContentDB(
            id=content_data['id'],
            title=content_data['title'],
            module=content_data['module'],
            chapter=content_data['chapter'],
            content=content_data['content'],
            type=content_data['type'],
            metadata=content_data['metadata'],
            source_path=content_data['source_path'],
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
            version=content_data['version']
        )
        
        session.add(db_content)
        session.commit()
        print(f"Saved content to database: {content_data['title']}")
        
        # Chunk the content
        chunking_service = ChunkingService()
        chunks = chunking_service.chunk_content(
            content=content_data['content'],
            content_id=content_data['id'],
            module=content_data['module'],
            chapter=content_data['chapter'],
            source_path=content_data['source_path'],
            metadata=content_data['metadata']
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
                'module': content_data['module'],
                'chapter': content_data['chapter'],
                'source_path': content_data['source_path'],
                'metadata': chunk.chunk_metadata
            })
        
        # Store in Qdrant
        qdrant_service.add_content_chunks(qdrant_chunks, embeddings)
        print(f"Indexed {len(chunks)} chunks to Qdrant for: {content_data['title']}")
        
    except Exception as e:
        session.rollback()
        print(f"Error indexing content: {e}")
        raise
    finally:
        session.close()


def main():
    parser = argparse.ArgumentParser(description='Index textbook content for RAG system')
    parser.add_argument('--source-path', required=True, help='Path to source MDX files')
    parser.add_argument('--chunk-size', type=int, default=1000, help='Size of text chunks')
    parser.add_argument('--overlap', type=int, default=100, help='Overlap between chunks')
    
    args = parser.parse_args()
    
    source_path = Path(args.source_path)
    
    if not source_path.exists():
        print(f"Source path does not exist: {source_path}")
        sys.exit(1)
    
    # Find all MDX files
    mdx_files = list(source_path.rglob("*.mdx")) + list(source_path.rglob("*.md"))
    
    if not mdx_files:
        print(f"No MDX or MD files found in {source_path}")
        sys.exit(1)
    
    print(f"Found {len(mdx_files)} files to process")
    
    # Process each file
    for file_path in mdx_files:
        try:
            content_data = process_mdx_file(file_path)
            index_single_content(content_data)
        except Exception as e:
            print(f"Error processing file {file_path}: {e}")
            continue
    
    print("Content indexing completed successfully!")


if __name__ == "__main__":
    main()