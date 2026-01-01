# AI-native Textbook: Physical AI & Humanoid Robotics

An interactive textbook with embedded RAG (Retrieval-Augmented Generation) chatbot for learning Physical AI & Humanoid Robotics.

## Overview

This project delivers a complete, high-quality, AI-native technical textbook focused on Physical AI & Humanoid Robotics. It features:

- Complete coverage of all modules: The Robotic Nervous System (ROS 2), The Digital Twin (Gazebo & Unity), The AI-Robot Brain (NVIDIA Isaac™), Vision-Language-Action (VLA) + Capstone
- Beautiful, professional Docusaurus site with premium futuristic robotic theme (cyan-blue accents, dark/light mode)
- Fully functional embedded RAG chatbot that answers questions using only the textbook content
- Hands-on, practical learning with code examples, diagrams, and simulations

## Tech Stack

- **Frontend**: Docusaurus (v3.x) for textbook content
- **Backend**: FastAPI for RAG functionality
- **Vector Store**: Qdrant Cloud for embeddings
- **Database**: Neon Serverless Postgres for metadata
- **Embeddings**: Cohere API
- **Deployment**: GitHub Pages/Vercel for frontend, cloud provider for backend

## Prerequisites

- Node.js (v18 or higher)
- Python (v3.11 or higher)
- pip package manager
- Git

## Setup

### 1. Clone the Repository

```bash
git clone [repository-url]
cd [repository-name]
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root with the required variables (see `.env` for template).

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
cd frontend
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

## Troubleshooting

### Common Issues

1. **Backend not connecting to Qdrant**:
   - Verify `QDRANT_URL` and `QDRANT_API_KEY` are correct
   - Check that your Qdrant cluster is accessible from your network

2. **Slow chatbot responses**:
   - Check that content has been properly indexed
   - Verify your Cohere API keys are valid and not rate-limited

3. **Frontend not connecting to backend**:
   - Ensure the backend server is running
   - Check CORS settings in the backend configuration

## Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for more details.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details."# ai-native-development-book-with-rag-chabot" 
