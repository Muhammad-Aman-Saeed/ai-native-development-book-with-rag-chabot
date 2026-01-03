#!/bin/bash

# Startup script for the AI Textbook backend

echo "Starting AI Textbook RAG Backend..."

# Navigate to the backend directory
cd /d "D:\governorit\quarter 4\prompt_enineering\hackathon_1\backend"

# Create a simple startup script
echo "Installing dependencies if needed..."
pip install -r requirements.txt

echo "Starting the backend server..."
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

echo "Backend server started on http://localhost:8000"
echo "API endpoints:"
echo "  - Health check: GET http://localhost:8000/"
echo "  - Chat endpoint: POST http://localhost:8000/api/v1/chat/query"
echo "  - All endpoints: http://localhost:8000/docs"