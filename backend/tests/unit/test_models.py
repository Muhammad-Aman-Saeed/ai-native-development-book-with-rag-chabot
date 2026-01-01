import pytest
from src.models.module import ModuleCreate
from src.models.textbook_content import TextbookContentCreate
from src.models.user_query import UserQueryCreate
from src.models.chatbot_response import ChatbotResponseCreate
from src.models.hardware_component import HardwareComponentCreate
from src.models.assessment import AssessmentCreate, Question
from src.models.weekly_schedule import WeeklyScheduleCreate
from datetime import datetime


def test_module_create():
    """Test ModuleCreate model"""
    module_data = ModuleCreate(
        name="Test Module",
        number=1,
        description="A test module",
        order=1
    )
    
    assert module_data.name == "Test Module"
    assert module_data.number == 1
    assert module_data.description == "A test module"
    assert module_data.order == 1


def test_textbook_content_create():
    """Test TextbookContentCreate model"""
    content_data = TextbookContentCreate(
        title="Test Content",
        module="Module 1",
        chapter="Chapter 1",
        content="This is test content.",
        type="text",
        source_path="/path/to/source"
    )
    
    assert content_data.title == "Test Content"
    assert content_data.module == "Module 1"
    assert content_data.chapter == "Chapter 1"
    assert content_data.content == "This is test content."
    assert content_data.type == "text"
    assert content_data.source_path == "/path/to/source"


def test_user_query_create():
    """Test UserQueryCreate model"""
    query_data = UserQueryCreate(
        session_id="session-123",
        query_text="What is ROS?",
        query_type="general"
    )
    
    assert query_data.session_id == "session-123"
    assert query_data.query_text == "What is ROS?"
    assert query_data.query_type == "general"


def test_chatbot_response_create():
    """Test ChatbotResponseCreate model"""
    response_data = ChatbotResponseCreate(
        query_id="query-123",
        response_text="ROS stands for Robot Operating System.",
        source_chunks=["chunk-1", "chunk-2"],
        confidence_score=0.95
    )
    
    assert response_data.query_id == "query-123"
    assert response_data.response_text == "ROS stands for Robot Operating System."
    assert response_data.source_chunks == ["chunk-1", "chunk-2"]
    assert response_data.confidence_score == 0.95


def test_hardware_component_create():
    """Test HardwareComponentCreate model"""
    hardware_data = HardwareComponentCreate(
        name="Test Hardware",
        category="Processor",
        description="A test hardware component",
        price_usd=100.0,
        recommended=True
    )
    
    assert hardware_data.name == "Test Hardware"
    assert hardware_data.category == "Processor"
    assert hardware_data.description == "A test hardware component"
    assert hardware_data.price_usd == 100.0
    assert hardware_data.recommended == True


def test_assessment_create():
    """Test AssessmentCreate model"""
    question = Question(
        id="q1",
        text="What is 2+2?",
        type="multiple_choice",
        options=["2", "4", "6", "8"],
        correct_answer="4",
        points=1
    )
    
    assessment_data = AssessmentCreate(
        title="Test Assessment",
        module_id="module-1",
        type="quiz",
        difficulty="beginner",
        questions=[question],
        instructions="Answer all questions."
    )
    
    assert assessment_data.title == "Test Assessment"
    assert assessment_data.module_id == "module-1"
    assert assessment_data.type == "quiz"
    assert assessment_data.difficulty == "beginner"
    assert len(assessment_data.questions) == 1
    assert assessment_data.questions[0].id == "q1"
    assert assessment_data.instructions == "Answer all questions."


def test_weekly_schedule_create():
    """Test WeeklyScheduleCreate model"""
    schedule_data = WeeklyScheduleCreate(
        week_number=1,
        module_id="module-1",
        title="Week 1: Introduction",
        topics=["Intro to ROS", "Basic Concepts"],
        readings=["Chapter 1", "Chapter 2"],
        assignments=["Assignment 1"],
        learning_objectives=["Understand basics"]
    )
    
    assert schedule_data.week_number == 1
    assert schedule_data.module_id == "module-1"
    assert schedule_data.title == "Week 1: Introduction"
    assert schedule_data.topics == ["Intro to ROS", "Basic Concepts"]
    assert schedule_data.readings == ["Chapter 1", "Chapter 2"]
    assert schedule_data.assignments == ["Assignment 1"]
    assert schedule_data.learning_objectives == ["Understand basics"]