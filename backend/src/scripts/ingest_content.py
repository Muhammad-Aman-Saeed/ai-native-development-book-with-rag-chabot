#!/usr/bin/env python3
"""
Content ingestion script for the AI-native textbook.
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
import uuid
from datetime import datetime

load_dotenv()

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 100) -> List[str]:
    """
    Split text into overlapping chunks
    """
    if len(text) <= chunk_size:
        return [text]
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        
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
                if optimal_break > chunk_size // 2:
                    end = start + optimal_break + 1  # Include the punctuation
        
        chunks.append(text[start:end])
        start = end - overlap if end - overlap > start else end  # Prevent infinite loop
    
    return chunks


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


def process_mdx_file(file_path: Path) -> List[Dict[str, Any]]:
    """
    Process an MDX file and return content chunks
    """
    print(f"Processing file: {file_path}")
    
    # Extract metadata
    metadata = extract_content_metadata(file_path)
    
    # Read file content
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove frontmatter if present
    content = re.sub(r'---\s*\n(.*?)\n---', '', content, count=1, flags=re.DOTALL)
    
    # Chunk the content
    text_chunks = chunk_text(content)
    
    # Create content chunks
    chunks = []
    for i, chunk_text in enumerate(text_chunks):
        chunk = {
            'content_id': str(uuid.uuid4()),
            'title': metadata['title'],
            'module': metadata['module'] or 'unknown_module',
            'chapter': metadata['chapter'] or 'unknown_chapter',
            'content': chunk_text,
            'type': metadata['type'],
            'metadata': metadata,
            'source_path': metadata['source_path'],
            'version': '1.0.0'
        }
        chunks.append(chunk)
    
    return chunks


def save_to_database(content_chunks: List[Dict[str, Any]]):
    """
    Save content chunks to the database
    """
    from sqlalchemy.orm import sessionmaker
    
    Session = sessionmaker(bind=engine)
    session = Session()
    
    try:
        for chunk in content_chunks:
            # Save to textbook_content table
            db_content = TextbookContentDB(
                id=chunk['content_id'],
                title=chunk['title'],
                module=chunk['module'],
                chapter=chunk['chapter'],
                content=chunk['content'],
                type=chunk['type'],
                content_metadata=chunk['metadata'],
                source_path=chunk['source_path'],
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow(),
                version=chunk['version']
            )
            
            session.add(db_content)
        
        session.commit()
        print(f"Saved {len(content_chunks)} content chunks to database")
    except Exception as e:
        session.rollback()
        print(f"Error saving to database: {e}")
        raise
    finally:
        session.close()


def save_to_qdrant(content_chunks: List[Dict[str, Any]]):
    """
    Save content chunks to Qdrant vector store
    """
    texts = [chunk['content'] for chunk in content_chunks]
    
    try:
        # Generate embeddings
        embeddings = embedding_service.get_embeddings(texts)
        
        # Prepare chunks for Qdrant
        qdrant_chunks = []
        for chunk in content_chunks:
            qdrant_chunks.append({
                'content_id': chunk['content_id'],
                'chunk_text': chunk['content'],
                'module': chunk['module'],
                'chapter': chunk['chapter'],
                'source_path': chunk['source_path'],
                'content_metadata': chunk['metadata']
            })
        
        # Save to Qdrant
        qdrant_service.add_content_chunks(qdrant_chunks, embeddings)
        print(f"Saved {len(content_chunks)} content chunks to Qdrant")
    except Exception as e:
        print(f"Error saving to Qdrant: {e}")
        raise


def main():
    parser = argparse.ArgumentParser(description='Ingest textbook content for RAG system')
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
    
    all_chunks = []
    
    # Process each file
    for file_path in mdx_files:
        try:
            chunks = process_mdx_file(file_path)
            all_chunks.extend(chunks)
        except Exception as e:
            print(f"Error processing file {file_path}: {e}")
            continue
    
    if not all_chunks:
        print("No content chunks were created")
        sys.exit(1)
    
    print(f"Processed {len(all_chunks)} content chunks")
    
    # Save to database
    save_to_database(all_chunks)
    
    # Save to Qdrant
    save_to_qdrant(all_chunks)
    
    print("Content ingestion completed successfully!")


if __name__ == "__main__":
    main()