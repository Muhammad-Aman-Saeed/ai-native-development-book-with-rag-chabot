# Content Ingestion Guide: AI-native Textbook

## Overview

This document provides instructions for ingesting textbook content into the RAG system. The AI-native textbook uses MDX files as the source format, which are processed and indexed for the RAG chatbot functionality.

## Content Format

### MDX Files
- Use MDX (Markdown with JSX) format for content
- Support for LaTeX equations using `$...$` for inline and `$$...$$` for blocks
- Support for code blocks with syntax highlighting
- Support for custom components (diagrams, interactive elements)

### File Structure
```
content/
├── module1/
│   ├── intro-to-ros2.mdx
│   ├── ros2-concepts.mdx
│   └── ...
├── module2/
│   ├── digital-twin-intro.mdx
│   └── ...
└── ...
```

### Frontmatter
Each MDX file should include frontmatter with metadata:

```md
---
title: Introduction to ROS 2
module: Module 1
chapter: Introduction
type: text
tags: [ros2, introduction, concepts]
---
```

## Ingestion Process

### Automated Ingestion
The system includes an automated content ingestion script that processes MDX files and indexes them for the RAG system:

```bash
cd backend
python -m scripts.ingest_content --source-path /path/to/content
```

### Manual Ingestion
For manual ingestion, use the content indexing endpoint:

```bash
curl -X POST "http://localhost:8000/api/v1/content/index" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Sample Content",
    "module": "Module 1",
    "chapter": "Introduction",
    "content": "Your content here...",
    "type": "text",
    "source_path": "/path/to/source"
  }'
```

## Content Chunking Strategy

The system automatically chunks content using the following strategy:
- **Chunk Size**: 1000 characters (with overlap)
- **Overlap**: 100 characters to maintain context
- **Break Points**: Prefer sentence boundaries when possible

## Embedding Generation

For each content chunk, the system generates embeddings using:
- Primary: Cohere embedding API
- Fallback: OpenAI embedding API

## Indexing Process

1. Content is parsed and validated
2. Content is chunked according to the strategy
3. Embeddings are generated for each chunk
4. Chunks are stored in the database
5. Embeddings are stored in Qdrant vector store
6. Content is made searchable

## Best Practices

### Content Structure
- Use clear headings and subheadings
- Break complex concepts into digestible sections
- Include examples and diagrams where appropriate

### Metadata
- Include relevant tags for better searchability
- Use consistent naming for modules and chapters
- Provide accurate source paths

### Images and Assets
- Store images in `static/img/`
- Use descriptive alt text
- Optimize images for web delivery

## Troubleshooting

### Content Not Appearing
- Verify the file is in the correct directory
- Check that the file has proper frontmatter
- Ensure the file extension is `.mdx`

### Search Not Working
- Verify content has been properly indexed
- Check that the Qdrant service is running
- Confirm embeddings were generated successfully

### Performance Issues
- Large files may take longer to process
- Consider breaking large documents into smaller chunks
- Monitor system resources during ingestion

## API Endpoints

### Index Content
- **Endpoint**: `POST /api/v1/content/index`
- **Request Body**: Content object with title, module, chapter, content, etc.
- **Response**: Indexing status and content ID

### Search Content
- **Endpoint**: `GET /api/v1/content/search`
- **Query Parameters**: `q` (query string), `limit` (max results)
- **Response**: Search results with relevance scores