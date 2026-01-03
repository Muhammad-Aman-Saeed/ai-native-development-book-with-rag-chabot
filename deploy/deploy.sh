#!/bin/bash

# Deployment script for AI-native Textbook on Physical AI & Humanoid Robotics

set -e  # Exit immediately if a command exits with a non-zero status

echo "Starting deployment process..."

# Check if we're in the correct directory
if [ ! -f "README.md" ]; then
  echo "Error: This script must be run from the project root directory"
  exit 1
fi

# Function to deploy frontend to GitHub Pages
deploy_frontend_gh_pages() {
  echo "Building and deploying frontend to GitHub Pages..."

  cd frontend

  # Install dependencies
  npm install

  # Build the site
  npm run build

  # Deploy to GitHub Pages
  npx gh-pages -d build -r origin -b gh-pages

  echo "Frontend deployed to GitHub Pages successfully!"
  cd ..
}

# Function to deploy backend to a cloud provider
deploy_backend() {
  echo "Preparing backend for deployment..."

  cd backend

  # Create a production-ready Docker image
  docker build -t ai-textbook-backend .

  # Tag the image for your registry (replace with your registry)
  # docker tag ai-textbook-backend your-registry/ai-textbook-backend:latest

  # Push the image (uncomment when ready)
  # docker push your-registry/ai-textbook-backend:latest

  echo "Backend Docker image created successfully!"
  cd ..
}

# Function to deploy to Vercel (frontend)
deploy_frontend_vercel() {
  echo "Deploying frontend to Vercel..."

  cd frontend

  # Install Vercel CLI if not already installed
  npm install -g vercel

  # Deploy to Vercel
  vercel --prod --env REACT_APP_API_URL=${REACT_APP_API_URL}

  cd ..
}

# Function to deploy both services using Docker Compose
deploy_docker_compose() {
  echo "Deploying both frontend and backend using Docker Compose..."

  # Check if docker-compose is available
  if ! command -v docker-compose &> /dev/null; then
    echo "docker-compose could not be found. Please install Docker Compose."
    exit 1
  fi

  # Copy .env.example to .env if .env doesn't exist
  if [ ! -f ".env" ]; then
    echo "Creating .env file from .env.example..."
    cp .env.example .env
    echo "Please update the .env file with your configuration before proceeding."
    echo "Deployment stopped. Please update .env and run again."
    exit 1
  fi

  # Build and start the services
  docker-compose up --build -d

  echo "Both frontend and backend deployed successfully with Docker Compose!"
  echo "Frontend is available at http://localhost:3000"
  echo "Backend API is available at http://localhost:8000"
}

# Function to deploy to production (cloud)
deploy_production() {
  echo "Deploying to production environment..."

  # Check if docker-compose is available
  if ! command -v docker-compose &> /dev/null; then
    echo "docker-compose could not be found. Please install Docker Compose."
    exit 1
  fi

  # Copy .env.example to .env if .env doesn't exist
  if [ ! -f ".env" ]; then
    echo "Creating .env file from .env.example..."
    cp .env.example .env
    echo "Please update the .env file with your production configuration before proceeding."
    echo "Deployment stopped. Please update .env and run again."
    exit 1
  fi

  # Build and start the services in detached mode
  docker-compose -f docker-compose.prod.yml up --build -d

  echo "Production deployment completed successfully!"
}

# Parse command line arguments
case "$1" in
  "frontend-gh-pages")
    deploy_frontend_gh_pages
    ;;
  "frontend-vercel")
    deploy_frontend_vercel
    ;;
  "backend")
    deploy_backend
    ;;
  "docker-compose")
    deploy_docker_compose
    ;;
  "production")
    deploy_production
    ;;
  "all")
    deploy_frontend_gh_pages
    deploy_backend
    ;;
  *)
    echo "Usage: $0 {frontend-gh-pages|frontend-vercel|backend|docker-compose|production|all}"
    echo "  frontend-gh-pages - Deploy frontend to GitHub Pages"
    echo "  frontend-vercel   - Deploy frontend to Vercel"
    echo "  backend          - Prepare backend for deployment"
    echo "  docker-compose   - Deploy both services using Docker Compose (local)"
    echo "  production       - Deploy to production environment"
    echo "  all              - Deploy both frontend and backend"
    exit 1
    ;;
esac

echo "Deployment completed successfully!"