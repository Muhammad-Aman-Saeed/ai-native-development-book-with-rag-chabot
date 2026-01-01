# API Documentation: AI-native Textbook

## Overview

This document provides comprehensive API documentation for the AI-native textbook with RAG chatbot. The API follows RESTful principles and provides endpoints for content management, chat functionality, hardware information, and assessments.

## Base URL

All API endpoints are relative to:
```
https://your-deployment-domain.com/api/v1
```

## Authentication

Most endpoints do not require authentication, but some administrative endpoints may require an API key. Include the API key in the request header:
```
Authorization: Bearer YOUR_API_KEY
```

## Common Response Format

Successful responses follow this format:
```json
{
  "status": "success",
  "data": { ... },
  "timestamp": "2025-12-25T10:00:00Z"
}
```

Error responses follow this format:
```json
{
  "status": "error",
  "error": {
    "code": "ERROR_CODE",
    "message": "Error message",
    "details": { ... }
  },
  "timestamp": "2025-12-25T10:00:00Z"
}
```

## Endpoints

### Health Check

#### GET /health

Check the health status of the API.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2025-12-25T10:00:00Z",
  "version": "0.1.0",
  "dependencies": {
    "qdrant": "healthy",
    "database": "healthy"
  }
}
```

### Content Management

#### GET /content/modules

Retrieve all available course modules.

**Response:**
```json
{
  "modules": [
    {
      "id": "module-1",
      "name": "Module 1: The Robotic Nervous System (ROS 2)",
      "description": "Introduction to ROS 2 concepts and architecture",
      "order": 1,
      "status": "published"
    }
  ]
}
```

#### GET /content/{module_id}/pages

Retrieve all pages within a specific module.

**Path Parameters:**
- `module_id`: ID of the module

**Response:**
```json
{
  "pages": [
    {
      "id": "module-1-intro",
      "title": "Introduction to ROS 2",
      "url": "/docs/module-1/intro",
      "content_type": "chapter"
    }
  ]
}
```

#### GET /content/search

Search for content across all modules.

**Query Parameters:**
- `q`: Search query string
- `limit`: Maximum number of results (default: 10, max: 50)

**Response:**
```json
{
  "results": [
    {
      "id": "content-id",
      "title": "Page Title",
      "url": "/docs/module-1/page",
      "excerpt": "Matching content excerpt...",
      "module": "Module 1: The Robotic Nervous System (ROS 2)",
      "score": 0.92
    }
  ],
  "total": 1
}
```

#### POST /content/index

Index textbook content for RAG functionality.

**Request Body:**
```json
{
  "title": "New Content",
  "module": "Module 1",
  "chapter": "Chapter 1",
  "content": "Full content text...",
  "type": "text",
  "metadata": {},
  "source_path": "/path/to/source"
}
```

**Response:**
```json
{
  "status": "success",
  "indexed_chunks": 5,
  "content_id": "content-id",
  "message": "Content indexed successfully"
}
```

### Chat Functionality

#### POST /chat/query

Submit a query to the RAG chatbot.

**Request Body:**
```json
{
  "query": "What is the main concept of ROS 2?",
  "session_id": "session-123",
  "selected_text": "ROS 2 is a set of software libraries and tools that help you build robot applications."
}
```

**Response:**
```json
{
  "id": "response-123",
  "query": "What is the main concept of ROS 2?",
  "response": "ROS 2 (Robot Operating System 2) is a set of software libraries and tools that help you build robot applications...",
  "sources": [
    {
      "id": "content-1",
      "title": "Introduction to ROS 2",
      "url": "/docs/module-1/intro"
    }
  ],
  "confidence": 0.92
}
```

#### GET /chat/session/{session_id}/history

Retrieve chat history for a session.

**Path Parameters:**
- `session_id`: ID of the chat session

**Response:**
```json
{
  "session_id": "session-123",
  "history": [
    {
      "query_id": "query-1",
      "query": "What is ROS 2?",
      "response": "ROS 2 is a set of software libraries...",
      "timestamp": "2025-12-25T10:00:00Z"
    }
  ]
}
```

### Hardware Information

#### GET /hardware/components

Retrieve all hardware components.

**Query Parameters:**
- `category`: Filter by category (optional)

**Response:**
```json
{
  "components": [
    {
      "id": "comp-1",
      "name": "NVIDIA Jetson Orin Nano",
      "category": "Processor",
      "description": "AI edge computing module...",
      "price_usd": 350,
      "recommended": true,
      "alternatives": ["Raspberry Pi 5", "Google Coral Dev Board"],
      "compatibility": {
        "Robot Platform": "Universal",
        "Power": "80W"
      },
      "source_url": "https://example.com",
      "last_updated": "2025-12-25T10:00:00Z"
    }
  ]
}
```

#### GET /hardware/components/{component_id}

Retrieve a specific hardware component.

**Response:**
```json
{
  "component": {
    "id": "comp-1",
    "name": "NVIDIA Jetson Orin Nano",
    // ... full component details
  }
}
```

#### GET /hardware/search

Search for hardware components.

**Query Parameters:**
- `q`: Search query string

**Response:**
```json
{
  "results": [
    {
      "id": "comp-1",
      "name": "NVIDIA Jetson Orin Nano",
      // ... component details
    }
  ],
  "total": 1
}
```

### Assessments

#### GET /assessments/modules/{module_id}

Retrieve all assessments for a specific module.

**Path Parameters:**
- `module_id`: ID of the module

**Response:**
```json
{
  "assessments": [
    {
      "id": "assessment-1",
      "title": "Module 1 Quiz",
      "module_id": "module-1",
      "type": "quiz",
      "difficulty": "intermediate",
      "questions": [
        {
          "id": "q1",
          "text": "What does ROS stand for?",
          "type": "multiple_choice",
          "options": ["Robot Operating System", "Robotic Operational Software", ...],
          "points": 1
        }
      ],
      "instructions": "Answer all questions.",
      "estimated_duration": "30 minutes",
      "scoring_guide": {},
      "created_at": "2025-12-25T10:00:00Z",
      "updated_at": "2025-12-25T10:00:00Z"
    }
  ]
}
```

#### GET /assessments/{assessment_id}

Retrieve a specific assessment.

**Response:**
```json
{
  "assessment": {
    "id": "assessment-1",
    "title": "Module 1 Quiz",
    // ... full assessment details
  }
}
```

## Error Codes

| Code | Description |
|------|-------------|
| 400 | Bad Request - Invalid input parameters |
| 401 | Unauthorized - Authentication required |
| 404 | Not Found - Requested resource does not exist |
| 422 | Unprocessable Entity - Validation error |
| 500 | Internal Server Error - Something went wrong |

## Rate Limiting

The API implements rate limiting to prevent abuse:
- 100 requests per minute per IP for unauthenticated requests
- 1000 requests per minute per API key for authenticated requests

## SDK and Client Libraries

### Python Example
```python
import requests

# Search for content
response = requests.get(
    "https://your-api.com/api/v1/content/search",
    params={"q": "ROS 2", "limit": 10}
)
results = response.json()["results"]

# Query the chatbot
response = requests.post(
    "https://your-api.com/api/v1/chat/query",
    json={
        "query": "What is ROS 2?",
        "session_id": "session-123"
    }
)
chat_response = response.json()
```

### JavaScript Example
```javascript
// Search for content
fetch('https://your-api.com/api/v1/content/search?q=ROS%202&limit=10')
  .then(response => response.json())
  .then(data => console.log(data.results));

// Query the chatbot
fetch('https://your-api.com/api/v1/chat/query', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    query: 'What is ROS 2?',
    session_id: 'session-123'
  })
})
  .then(response => response.json())
  .then(data => console.log(data.response));
```

## Testing the API

### Using curl

Health check:
```bash
curl -X GET "https://your-api.com/api/v1/health"
```

Content search:
```bash
curl -X GET "https://your-api.com/api/v1/content/search?q=robotics&limit=5"
```

Chat query:
```bash
curl -X POST "https://your-api.com/api/v1/chat/query" \
  -H "Content-Type: application/json" \
  -d '{"query": "What is ROS 2?", "session_id": "test-session"}'
```

## Versioning

The API uses URI versioning (e.g., `/api/v1`). Breaking changes will increment the major version number.

## Support

For API support, please contact the development team or refer to the project documentation.