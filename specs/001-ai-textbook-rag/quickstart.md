# Quickstart Guide: AI-native Textbook on Physical AI & Humanoid Robotics

## Prerequisites

- Node.js (v18 or higher)
- Python (v3.11 or higher)
- pip package manager
- Git
- Access to the following services:
  - Qdrant Cloud account with cluster details
  - Neon Serverless Postgres account
  - Cohere API key (or OpenAI API key as fallback)

## Setup

### 1. Clone the Repository
```bash
git clone [repository-url]
cd [repository-name]
```

### 2. Set Up Environment Variables
Create a `.env` file in the project root with the following variables:

```env
# Qdrant Configuration
QDRANT_URL=your-qdrant-cluster-url
QDRANT_API_KEY=your-qdrant-api-key
QDRANT_COLLECTION_NAME=textbook_content

# Neon Postgres Configuration
NEON_DATABASE_URL=your-neon-postgres-connection-string

# Embedding Service Configuration
COHERE_API_KEY=your-cohere-api-key
OPENAI_API_KEY=your-openai-api-key  # Fallback if Cohere is unavailable

# Backend Configuration
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
```

### 3. Set Up Backend (FastAPI)

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Start the backend server:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The backend API will be available at `http://localhost:8000`.

### 4. Set Up Frontend (Docusaurus)

1. Navigate to the frontend directory:
```bash
cd frontend  # or project root if Docusaurus is not in a subdirectory
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run start
```

The frontend will be available at `http://localhost:3000`.

## Content Ingestion

To index textbook content for the RAG chatbot:

1. Ensure the backend server is running
2. Run the content ingestion script:
```bash
cd backend
python -m scripts.ingest_content --source-path /path/to/textbook/mdx/files
```

This will process the MDX files, chunk the content, generate embeddings, and store them in Qdrant.

## Running Tests

### Backend Tests
```bash
cd backend
python -m pytest tests/
```

### Frontend Tests
```bash
cd frontend
npm run test
```

## Building for Production

### Backend
```bash
# The backend is designed to run as a service
# Use a process manager or containerization for production
```

### Frontend
```bash
npm run build
```

## Deployment

### Frontend Deployment
The Docusaurus site can be deployed to:
- GitHub Pages
- Vercel
- Netlify
- Any static hosting service

### Backend Deployment
The FastAPI backend can be deployed to:
- Heroku
- Render
- Railway
- AWS, GCP, or Azure
- Containerized with Docker

### Environment Variables for Deployment
Ensure all required environment variables are set in your deployment environment as listed in the setup section.

## Troubleshooting

### Common Issues

1. **Backend not connecting to Qdrant**:
   - Verify `QDRANT_URL` and `QDRANT_API_KEY` are correct
   - Check that your Qdrant cluster is accessible from your network

2. **Slow chatbot responses**:
   - Check that content has been properly indexed
   - Verify your Cohere/OpenAI API keys are valid and not rate-limited

3. **Frontend not connecting to backend**:
   - Ensure the backend server is running
   - Check CORS settings in the backend configuration

### Getting Help
- Check the logs in both frontend and backend for error messages
- Verify all environment variables are correctly set
- Ensure all prerequisites are installed and accessible

## Next Steps

1. Customize the Docusaurus theme to match the futuristic robotic aesthetic
2. Add the course content in MDX format to the `/docs` directory
3. Fine-tune the RAG parameters for optimal chatbot performance
4. Set up automated deployment pipelines