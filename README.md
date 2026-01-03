# AI-native Textbook: Physical AI & Humanoid Robotics

This is a full-stack application with an AI-powered textbook frontend and a RAG (Retrieval Augmented Generation) backend.

## Project Structure

- `frontend/` - Docusaurus-based frontend with AI chatbot widget
- `backend/` - FastAPI backend with RAG capabilities
- `deploy/` - Deployment scripts

## Prerequisites

- Node.js 18+ 
- Python 3.11+
- Docker and Docker Compose
- API keys for embedding services (Cohere or OpenAI)

## Quick Start with Docker Compose

The easiest way to run the application is using Docker Compose:

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Update the `.env` file with your configuration and API keys

3. Start the services:
   ```bash
   docker-compose up --build
   ```

The frontend will be available at `http://localhost:3000` and the backend API at `http://localhost:8000`.

## Manual Setup

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. Start the backend:
   ```bash
   python main.py
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. Start the development server:
   ```bash
   npm start
   ```

## Deployment

### Using the Deployment Script

Run the deployment script from the project root:

```bash
# For local Docker Compose deployment
./deploy/deploy.sh docker-compose

# For production deployment
./deploy/deploy.sh production
```

### Manual Deployment

For production deployment, you can use the provided docker-compose.prod.yml file:

```bash
docker-compose -f docker-compose.prod.yml up --build -d
```

## Environment Variables

### Backend (.env)

- `QDRANT_URL` - URL for Qdrant vector database
- `QDRANT_API_KEY` - API key for Qdrant
- `QDRANT_COLLECTION_NAME` - Name of the collection to use
- `NEON_DATABASE_URL` - Database connection string
- `COHERE_API_KEY` - Cohere API key for embeddings
- `OPENAI_API_KEY` - OpenAI API key for embeddings
- `FRONTEND_URL` - URL of the frontend for CORS
- `DEBUG` - Enable debug mode (true/false)

### Frontend (.env)

- `REACT_APP_API_URL` - URL of the backend API

## API Endpoints

The backend provides the following key endpoints:

- `GET /` - Health check
- `POST /api/v1/chat/query` - Chat with the RAG bot
- `GET /api/v1/chat/session/{session_id}/history` - Get chat history
- `GET /api/v1/health/status` - Health status
- `GET /api/v1/content/search` - Search content

## Architecture

- **Frontend**: Docusaurus-based static site with React components
- **Backend**: FastAPI application with PostgreSQL and Qdrant integration
- **RAG System**: Uses embeddings to provide contextual responses
- **Deployment**: Docker Compose for containerization

## Troubleshooting

If you encounter issues:

1. Make sure all environment variables are properly set
2. Check that the backend is running before starting the frontend
3. Verify that the API keys are valid and have the necessary permissions
4. Check the logs in Docker Compose: `docker-compose logs -f`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request"# ai-development-textbook" 
