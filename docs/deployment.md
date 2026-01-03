# Deployment Guide: AI-native Textbook on Physical AI & Humanoid Robotics

## Overview

This document provides instructions for deploying the AI-native textbook with RAG chatbot to multiple platforms: Vercel (frontend), GitHub Pages (frontend alternative), and Hugging Face Spaces (backend).

## Prerequisites

Before deploying, ensure you have:

- Docker and Docker Compose (for containerized deployment)
- Node.js (v18+) and npm (for building frontend)
- Python (v3.11+) and pip (for backend)
- Access to the following services:
  - Qdrant Cloud account with cluster details
  - Neon Serverless Postgres account
  - Cohere API key (or OpenAI API key as fallback)

## Environment Configuration

Create a `.env` file with the following variables:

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

## Deployment Options

### Option 1: Deploy Frontend to Vercel

1. Install Vercel CLI:
```bash
npm install -g vercel
```

2. Navigate to the frontend directory:
```bash
cd frontend
```

3. Deploy to Vercel:
```bash
vercel --prod
```

4. During setup, you may need to specify:
   - Project name: `ai-textbook-frontend`
   - Framework: `Docusaurus`
   - Build command: `npm run build`
   - Output directory: `build`

5. Set environment variables in Vercel dashboard:
   - `NEXT_PUBLIC_API_URL`: Your backend API URL (e.g., https://your-backend.hf.space/api/v1)

### Option 2: Deploy Frontend to GitHub Pages

1. Build the site:
```bash
cd frontend
npm run build
```

2. Deploy using the deployment script:
```bash
./deploy/deploy.sh frontend-gh-pages
```

3. Or manually using gh-pages:
```bash
npx gh-pages -d build -r origin -b gh-pages
```

4. Ensure your GitHub repository settings have GitHub Pages enabled for the `gh-pages` branch.

### Option 3: Deploy Backend to Hugging Face Spaces

1. Create a Hugging Face account and Space
2. Choose "Docker" SDK and "CPU" hardware
3. Add your repository as a git submodule or copy the backend files
4. Ensure your `space.yml` file is in the root directory
5. Add your environment variables in the Space secrets:
   - `QDRANT_URL`
   - `QDRANT_API_KEY`
   - `NEON_DATABASE_URL`
   - `COHERE_API_KEY`
   - `OPENAI_API_KEY`

6. The backend will be available at: `https://your-username-hf-space.hf.space`

### Option 4: Containerized Deployment (Docker)

#### Backend Deployment

1. Navigate to the backend directory:
```bash
cd backend
```

2. Build and run with Docker Compose:
```bash
docker-compose up -d --build
```

The backend API will be available at `http://localhost:8000`.

#### Frontend Deployment

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Build the static site:
```bash
npm run build
```

3. Serve with Docker:
```bash
docker build -t ai-textbook-frontend .
docker run -d -p 3000:3000 ai-textbook-frontend
```

## Content Ingestion

After deploying the backend, you need to index your textbook content:

1. Ensure the backend service is running
2. Run the content ingestion script:
```bash
cd backend
python -m scripts.ingest_content --source-path /path/to/textbook/mdx/files
```

This will process the MDX files, chunk the content, generate embeddings, and store them in Qdrant.

## Configuration for Production

For production deployments, consider these additional configurations:

### Security
- Enable HTTPS with TLS certificates
- Implement proper authentication if needed
- Set up a reverse proxy (e.g., Nginx) for additional security

### Performance
- Configure CDN for static assets
- Set up caching layers (Redis) for frequently accessed content
- Optimize database connections and queries

### Scaling
- Use load balancers for multiple backend instances
- Configure auto-scaling based on traffic
- Implement proper database connection pooling

## Troubleshooting

### Common Issues

1. **Backend not connecting to Qdrant**:
   - Verify `QDRANT_URL` and `QDRANT_API_KEY` are correct
   - Check that your Qdrant cluster is accessible from your deployment environment

2. **Slow chatbot responses**:
   - Check that content has been properly indexed
   - Verify your Cohere/OpenAI API keys are valid and not rate-limited
   - Monitor backend resource usage

3. **Frontend not connecting to backend**:
   - Ensure the backend service is running and accessible
   - Check CORS settings in the backend configuration
   - Verify API endpoint configuration in the frontend

### Getting Help

- Check application logs in both frontend and backend
- Verify all environment variables are correctly set
- Confirm network connectivity between components
- Review the health endpoint status: `GET /api/v1/health`

## Rollback Procedure

To rollback to a previous version:

1. For containerized deployments, use the previous Docker image tag
2. For PaaS deployments, use the platform's rollback feature
3. For manual deployments, restore from a previous backup and redeploy

## Next Steps

1. Set up automated CI/CD pipelines
2. Configure monitoring and alerting
3. Implement backup and disaster recovery procedures
4. Set up performance testing for ongoing optimization