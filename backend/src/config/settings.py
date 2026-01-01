from pydantic_settings import BaseSettings
from typing import Optional
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Settings(BaseSettings):
    # Qdrant Configuration
    qdrant_url: str = ""
    qdrant_api_key: str = ""
    qdrant_collection_name: str = "textbook_content"

    # Neon Postgres Configuration
    neon_database_url: str = ""

    # Embedding Service Configuration
    cohere_api_key: str = ""
    openai_api_key: str = ""

    # Backend Configuration
    backend_host: str = "0.0.0.0"
    backend_port: int = 8000

    # Frontend Configuration
    frontend_url: str = "*"

    # Application Configuration
    app_name: str = "AI Textbook RAG Backend"
    app_version: str = "0.1.0"
    debug: bool = False

    # RAG Configuration
    embedding_model: str = "embed-multilingual-v3.0"
    max_chunk_size: int = 1000
    chunk_overlap: int = 100
    retrieval_limit: int = 10

    # Validation
    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'
        case_sensitive = True
        extra = 'ignore'  # This allows extra fields without validation errors

    def validate_config(self):
        """Validate that required configuration values are present"""
        errors = []

        # For development, we can proceed with mock services if required services are not available
        # Only check for critical errors that would prevent startup
        if not self.cohere_api_key and not self.openai_api_key:
            print("Warning: No embedding API keys provided. Using mock embeddings.")

        # For Qdrant, we can proceed with a mock implementation if not available
        if not self.qdrant_url:
            print("Warning: QDRANT_URL not provided. Using mock Qdrant implementation.")

        # For database, we can proceed with SQLite for development
        if not self.neon_database_url:
            print("Warning: NEON_DATABASE_URL not provided. Using SQLite for development.")

        # If we have critical errors, raise them
        if errors:
            raise ValueError(f"Configuration validation failed: {'; '.join(errors)}")

        return True


# Create a global settings instance
settings = Settings()

# Validate the configuration on startup
try:
    settings.validate_config()
except ValueError as e:
    print(f"Configuration error: {e}")
    raise
