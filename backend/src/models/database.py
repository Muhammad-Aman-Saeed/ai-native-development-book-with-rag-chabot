from sqlalchemy import create_engine, Column, String, Integer, Text, DateTime, JSON, Float, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv(override=True)

# Database setup
NEON_DATABASE_URL = os.getenv("NEON_DATABASE_URL")
DATABASE_URL = os.getenv("DATABASE_URL")

# Use Neon Postgres if available, otherwise fallback to local SQLite for development
if NEON_DATABASE_URL:
    # Configure the engine with connection pooling and proper SSL settings for Neon
    engine = create_engine(
        NEON_DATABASE_URL,
        pool_size=5,
        max_overflow=10,
        pool_pre_ping=True,  # Verify connections before use
        pool_recycle=300,    # Recycle connections after 5 minutes to prevent timeouts
        echo=False           # Set to True for SQL query logging during debugging
    )
else:
    # Use local SQLite for development when no external DB is configured
    DATABASE_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'textbook.db')
    engine = create_engine(f"sqlite:///{DATABASE_PATH}",
                          connect_args={"check_same_thread": False},  # Required for SQLite
                          echo=False)  # Set to True for SQL query logging during debugging

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Database models
class ModuleDB(Base):
    __tablename__ = "modules"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    number = Column(Integer)
    description = Column(Text)
    order = Column(Integer, unique=True)
    estimated_duration = Column(String, nullable=True)
    learning_objectives = Column(JSON, default=[])
    prerequisites = Column(JSON, default=[])
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class TextbookContentDB(Base):
    __tablename__ = "textbook_content"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, index=True)
    module = Column(String, index=True)
    chapter = Column(String, index=True)
    content = Column(Text)
    type = Column(String)
    content_metadata = Column(JSON, default={})
    source_path = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    version = Column(String, default="1.0.0")


class ContentChunkDB(Base):
    __tablename__ = "content_chunks"

    id = Column(String, primary_key=True, index=True)
    content_id = Column(String, index=True)
    chunk_text = Column(Text)
    chunk_metadata = Column(JSON, default={})
    char_start = Column(Integer)
    char_end = Column(Integer)
    token_count = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    similarity_score = Column(Float, nullable=True)


class UserQueryDB(Base):
    __tablename__ = "user_queries"

    id = Column(String, primary_key=True, index=True)
    session_id = Column(String, index=True)
    query_text = Column(Text)
    query_type = Column(String, default="general")  # general, selected_text, clarification
    selected_text = Column(Text, nullable=True)
    source_page = Column(String, nullable=True)
    user_id = Column(String, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)


class ChatbotResponseDB(Base):
    __tablename__ = "chatbot_responses"

    id = Column(String, primary_key=True, index=True)
    query_id = Column(String, index=True)
    response_text = Column(Text)
    source_chunks = Column(JSON, default=[])
    confidence_score = Column(Float, default=0.0)
    feedback_status = Column(String, default="none")  # positive, negative, neutral, none
    response_metadata = Column(JSON, default={})
    timestamp = Column(DateTime, default=datetime.utcnow)


class HardwareComponentDB(Base):
    __tablename__ = "hardware_components"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, index=True)
    category = Column(String, index=True)
    description = Column(Text)
    price_usd = Column(Float)
    recommended = Column(Boolean, default=False)
    alternatives = Column(JSON, default=[])
    compatibility = Column(JSON, default={})
    source_url = Column(String)
    last_updated = Column(DateTime, default=datetime.utcnow)


class AssessmentDB(Base):
    __tablename__ = "assessments"

    id = Column(String, primary_key=True, index=True)
    title = Column(String)
    module_id = Column(String, index=True)
    type = Column(String)  # quiz, exercise, assignment, project
    difficulty = Column(String)  # beginner, intermediate, advanced
    questions = Column(JSON, default=[])
    instructions = Column(Text)
    estimated_duration = Column(String)
    scoring_guide = Column(JSON, default={})
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class WeeklyScheduleDB(Base):
    __tablename__ = "weekly_schedules"

    id = Column(String, primary_key=True, index=True)
    week_number = Column(Integer, index=True)
    module_id = Column(String, index=True)
    title = Column(String)
    topics = Column(JSON, default=[])
    readings = Column(JSON, default=[])
    assignments = Column(JSON, default=[])
    learning_objectives = Column(JSON, default=[])
    estimated_effort = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)