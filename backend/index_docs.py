"""
Script to index documentation files for the RAG system
"""
import os
import re
import sys
import hashlib
from typing import List
from pathlib import Path

# Add the src directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.services.embedding_service import embedding_service
from src.services.qdrant_client import qdrant_service


def extract_text_from_md(file_path: str) -> str:
    """Extract text content from markdown file, excluding headers and metadata"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Remove frontmatter (metadata at the beginning)
    content = re.sub(r'^---\n.*?\n---\n', '', content, flags=re.DOTALL)
    
    # Remove markdown headers and code blocks
    # Remove headers (# Header)
    content = re.sub(r'^#+\s.*$', '', content, flags=re.MULTILINE)
    # Remove code blocks
    content = re.sub(r'```.*?```', '', content, flags=re.DOTALL)
    # Remove inline code
    content = re.sub(r'`.*?`', '', content)
    # Remove links but keep the text
    content = re.sub(r'\[(.*?)\]\(.*?\)', r'\1', content)
    
    # Clean up extra whitespace
    content = re.sub(r'\n\s*\n', '\n\n', content)
    
    return content.strip()


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """Split text into overlapping chunks"""
    import re
    sentences = re.split(r'[.!?]+\s+', text)
    chunks = []
    current_chunk = ""

    for sentence in sentences:
        if len(current_chunk) + len(sentence) < chunk_size:
            current_chunk += sentence + ". "
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())

            # Create overlapping chunk
            words = current_chunk.split()
            overlap_words = words[-overlap:] if len(words) > overlap else words
            current_chunk = " ".join(overlap_words) + " " + sentence + ". "

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


def get_module_and_chapter(file_path: str) -> tuple:
    """Extract module and chapter from file path"""
    path_parts = Path(file_path).parts

    # Look for module and chapter in path
    module = "General"
    chapter = "Introduction"

    for i, part in enumerate(path_parts):
        if 'module' in part.lower():
            module = part
            if i + 1 < len(path_parts):
                chapter = Path(file_path).stem  # Use filename as chapter
            break
        elif 'intro' in part.lower() or 'index' in part.lower():
            module = "Introduction"
            chapter = Path(file_path).stem
            break

    return module, chapter


def index_documentation(docs_dir: str = "../frontend/docs"):
    """Index all documentation files"""
    print(f"Indexing documentation from {docs_dir}")

    # Convert relative path to absolute path based on the frontend directory
    frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
    docs_abs_path = os.path.join(frontend_path, "docs")

    if not os.path.exists(docs_abs_path):
        print(f"Documentation directory not found: {docs_abs_path}")
        return

    md_files = []
    for root, dirs, files in os.walk(docs_abs_path):
        for file in files:
            if file.endswith('.md') or file.endswith('.mdx'):
                md_files.append(os.path.join(root, file))

    print(f"Found {len(md_files)} markdown files to index")

    all_chunks = []
    all_vectors = []

    for file_path in md_files:
        print(f"Processing {file_path}")

        try:
            # Extract text from file
            text = extract_text_from_md(file_path)

            # Skip if text is too short
            if len(text) < 50:
                continue

            # Create chunks
            text_chunks = chunk_text(text)

            # Get module and chapter
            module, chapter = get_module_and_chapter(file_path)

            # Process each chunk
            for i, chunk_text_value in enumerate(text_chunks):
                if len(chunk_text_value.strip()) < 20:  # Skip very short chunks
                    continue

                # Create content chunk
                chunk_id = hashlib.md5(f"{file_path}_{i}".encode()).hexdigest()

                chunk_data = {
                    "content_id": chunk_id,
                    "chunk_text": chunk_text_value,
                    "module": module,
                    "chapter": chapter,
                    "source_path": file_path,
                    "metadata": {
                        "file_path": file_path,
                        "chunk_index": i,
                        "original_file": os.path.basename(file_path)
                    }
                }

                # Generate embedding for the chunk
                try:
                    embedding = embedding_service.get_single_embedding(chunk_text_value)
                    all_chunks.append(chunk_data)
                    all_vectors.append(embedding)
                    print(f"  Indexed chunk {i+1}/{len(text_chunks)}")
                except Exception as e:
                    print(f"  Error generating embedding for chunk {i}: {e}")
                    continue

        except Exception as e:
            print(f"Error processing file {file_path}: {e}")
            continue

    print(f"Generated {len(all_chunks)} chunks with embeddings")

    if all_chunks:
        # Add all chunks to Qdrant
        try:
            qdrant_service.add_content_chunks(all_chunks, all_vectors)
            print(f"Successfully indexed {len(all_chunks)} content chunks to Qdrant")
        except Exception as e:
            print(f"Error adding chunks to Qdrant: {e}")
    else:
        print("No content was indexed. The RAG system will use mock responses.")


if __name__ == "__main__":
    # Change to the directory where this script is located
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    # Index the documentation
    index_documentation()