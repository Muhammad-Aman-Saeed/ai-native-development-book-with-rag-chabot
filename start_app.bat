#!/bin/bash

# Startup script for the full AI Textbook application

echo "Starting AI Textbook Application..."

# Start the backend server in the background
echo "Starting backend server..."
cd /d "D:\governorit\quarter 4\prompt_enineering\hackathon_1\backend"
start cmd /k "cd /d \"D:\governorit\quarter 4\prompt_enineering\hackathon_1\backend\" && uvicorn main:app --host 0.0.0.0 --port 8000 --reload"

# Wait a moment for the backend to start
timeout 5

# Start the frontend server
echo "Starting frontend server..."
cd /d "D:\governorit\quarter 4\prompt_enineering\hackathon_1\frontend"
start cmd /k "cd /d \"D:\governorit\quarter 4\prompt_enineering\hackathon_1\frontend\" && npm start"

echo "Application started!"
echo "Backend server should be available at http://localhost:8000"
echo "Frontend should be available at http://localhost:3000"
echo ""
echo "To access the application:"
echo "  - Frontend: http://localhost:3000"
echo "  - Backend API: http://localhost:8000"
echo "  - Backend API Docs: http://localhost:8000/docs"