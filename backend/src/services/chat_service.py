from typing import List, Optional
from sqlalchemy.orm import Session
from src.models.database import TextbookContentDB, ContentChunkDB, UserQueryDB, ChatbotResponseDB
from src.models.user_query import UserQuery, UserQueryCreate
from src.models.chatbot_response import ChatbotResponse, ChatbotResponseCreate
from src.services.embedding_service import embedding_service
from src.services.qdrant_client import qdrant_service
from src.services.content_service import ContentService
import uuid
from datetime import datetime
import os


class ChatService:
    def __init__(self, db: Session):
        self.db = db
        self.content_service = ContentService(db)

    def create_user_query(self, query_data: UserQueryCreate) -> UserQuery:
        """Create a new user query"""
        try:
            db_query = UserQueryDB(
                id=str(uuid.uuid4()),
                session_id=query_data.session_id,
                query_text=query_data.query_text,
                query_type=query_data.query_type,
                selected_text=query_data.selected_text,
                source_page=query_data.source_page,
                user_id=query_data.user_id,
                timestamp=datetime.utcnow()
            )

            self.db.add(db_query)
            self.db.commit()
            self.db.refresh(db_query)

            return UserQuery(
                id=db_query.id,
                session_id=db_query.session_id,
                query_text=db_query.query_text,
                query_type=db_query.query_type,
                selected_text=db_query.selected_text,
                source_page=db_query.source_page,
                user_id=db_query.user_id,
                timestamp=db_query.timestamp
            )
        except Exception as e:
            print(f"Database error creating user query: {e}")
            # Return a minimal query object to allow the chat to continue
            return UserQuery(
                id=str(uuid.uuid4()),
                session_id=query_data.session_id,
                query_text=query_data.query_text,
                query_type=query_data.query_type,
                selected_text=query_data.selected_text,
                source_page=query_data.source_page,
                user_id=query_data.user_id,
                timestamp=datetime.utcnow()
            )

    def get_query_by_id(self, query_id: str) -> Optional[UserQuery]:
        """Get a user query by its ID"""
        db_query = self.db.query(UserQueryDB).filter(UserQueryDB.id == query_id).first()

        if not db_query:
            return None

        return UserQuery(
            id=db_query.id,
            session_id=db_query.session_id,
            query_text=db_query.query_text,
            query_type=db_query.query_type,
            selected_text=db_query.selected_text,
            source_page=db_query.source_page,
            user_id=db_query.user_id,
            timestamp=db_query.timestamp
        )

    def create_chatbot_response(self, response_data: ChatbotResponseCreate) -> ChatbotResponse:
        """Create a new chatbot response"""
        try:
            db_response = ChatbotResponseDB(
                id=str(uuid.uuid4()),
                query_id=response_data.query_id,
                response_text=response_data.response_text,
                source_chunks=response_data.source_chunks,
                confidence_score=response_data.confidence_score,
                feedback_status=response_data.feedback_status,
                response_metadata=response_data.response_metadata,
                timestamp=datetime.utcnow()
            )

            self.db.add(db_response)
            self.db.commit()
            self.db.refresh(db_response)

            return ChatbotResponse(
                id=db_response.id,
                query_id=db_response.query_id,
                response_text=db_response.response_text,
                source_chunks=db_response.source_chunks,
                confidence_score=db_response.confidence_score,
                feedback_status=db_response.feedback_status,
                response_metadata=db_response.response_metadata,
                timestamp=db_response.timestamp
            )
        except Exception as e:
            print(f"Database error creating chatbot response: {e}")
            # Return a minimal response object to allow the chat to continue
            return ChatbotResponse(
                id=str(uuid.uuid4()),
                query_id=response_data.query_id,
                response_text=response_data.response_text,
                source_chunks=response_data.source_chunks,
                confidence_score=response_data.confidence_score,
                feedback_status=response_data.feedback_status,
                response_metadata=response_data.response_metadata,
                timestamp=datetime.utcnow()
            )

    def generate_response(self, query: str, session_id: str, selected_text: Optional[str] = None) -> ChatbotResponse:
        """Generate a response to a user query using RAG"""
        # Create the user query first
        user_query = UserQueryCreate(
            session_id=session_id,
            query_text=query,
            query_type="selected_text" if selected_text else "general",
            selected_text=selected_text,
            source_page=None,
            user_id=None
        )
        created_query = self.create_user_query(user_query)

        # Prepare the search query based on whether text was selected
        search_query = selected_text if selected_text else query

        # Get embedding for the search query
        query_embedding = embedding_service.get_single_embedding(search_query)

        # Search in Qdrant for relevant content
        search_results = qdrant_service.search_content(query_embedding, search_query, limit=5)

        # Prepare context from search results
        context_parts = []
        source_chunks = []
        for result in search_results:
            payload = result["payload"]
            chunk_text = payload.get("chunk_text", "")
            if chunk_text:
                context_parts.append(chunk_text)
                source_chunks.append(payload.get("content_id", ""))

        # Combine context
        context = "\n\n".join(context_parts)

        # Generate response using context from RAG system
        if context:
            # Provide a response based on the retrieved context
            # Add more variation to the response to make it unique per query
            intro_variants = [
                f"Based on the textbook content:\n\n{context[:800]}{'...' if len(context) > 800 else ''}\n\nQuestion: {query}\n\nThis information comes from the AI-native textbook on Physical AI & Humanoid Robotics. The system retrieved this relevant content based on your query.",
                f"According to the textbook materials:\n\n{context[:800]}{'...' if len(context) > 800 else ''}\n\nRegarding your question about '{query}':\n\nThe RAG system found this relevant information in the knowledge base.",
                f"From the textbook knowledge base:\n\n{context[:800]}{'...' if len(context) > 800 else ''}\n\nYour query: '{query}'\n\nThe system identified this content as relevant to your question.",
                f"Here's what the textbook says:\n\n{context[:800]}{'...' if len(context) > 800 else ''}\n\nFor your question '{query}':\n\nThis content was retrieved as relevant by the RAG system."
            ]
            # Use a hash of the query to select a different variant for each unique query
            variant_index = hash(query) % len(intro_variants)
            response_text = intro_variants[variant_index]
            confidence_score = 0.8  # Higher confidence when we have relevant context from the knowledge base
        else:
            # When no context is available, provide a more informative response
            response_text = f"I searched the textbook knowledge base for information related to your query '{query}', but I couldn't find specific content that matches your question. The RAG system relies on properly indexed content to provide accurate answers. Try rephrasing your question or check if the content exists in the textbook modules."

            # Enhance the response with more helpful information based on query keywords
            if "ros" in query.lower() or "ros2" in query.lower():
                response_text += "\n\nHowever, I can tell you that ROS (Robot Operating System) is a flexible framework for writing robot software. It provides libraries and tools to help create robot applications. ROS 2 is the next generation of ROS with improved features for security, real-time operation, and multi-robot systems."

            elif "ai" in query.lower() or "robot" in query.lower():
                response_text += "\n\nHowever, I can tell you that AI in robotics involves applying artificial intelligence techniques to enable robots to perceive, reason, plan, and act in complex environments. This includes areas like computer vision, natural language processing, and machine learning."

            elif "navigation" in query.lower():
                response_text += "\n\nHowever, I can tell you that navigation in robotics involves the ability of a robot to move autonomously from one location to another. This typically involves perception, mapping, path planning, and motion control components."

            elif "perception" in query.lower() or "sensor" in query.lower():
                response_text += "\n\nHowever, I can tell you that perception in robotics involves enabling robots to understand their environment through various sensors like cameras, lidar, and IMUs. This is a critical component for autonomous operation."

            elif "machine learning" in query.lower() or "ml" in query.lower():
                response_text += "\n\nHowever, I can tell you that machine learning in robotics involves training algorithms to recognize patterns, make decisions, and adapt to new situations. Common approaches include supervised learning, unsupervised learning, and reinforcement learning."

            elif "computer vision" in query.lower() or "cv" in query.lower():
                response_text += "\n\nHowever, I can tell you that computer vision in robotics enables robots to interpret and understand visual information from the world around them. This includes tasks like object detection, recognition, tracking, and scene understanding."

            elif "control" in query.lower() or "motion planning" in query.lower():
                response_text += "\n\nHowever, I can tell you that robot control involves algorithms and systems that determine how a robot moves and behaves. Motion planning focuses on finding collision-free paths for robots to navigate through their environment."

            elif "hardware" in query.lower() or "actuator" in query.lower() or "sensor" in query.lower():
                response_text += "\n\nHowever, I can tell you that hardware in robotics encompasses the physical components of robotic systems, including actuators, sensors, processors, and structural elements. These components work together to enable robots to interact with their environment."

            elif "ethics" in query.lower() or "safety" in query.lower():
                response_text += "\n\nHowever, I can tell you that ethics and safety in robotics are critical considerations that involve ensuring robots operate safely around humans and make ethical decisions. This includes fail-safe mechanisms, ethical programming, and human-robot interaction protocols."

            confidence_score = 0.3  # Lower confidence when no relevant context found

        # Attempt to call OpenAI API
        openai_api_key = os.getenv("OPENAI_API_KEY")
        if openai_api_key and openai_api_key != "your-openai-api-key" and len(openai_api_key) > 20:
            try:
                # Import openai here to avoid issues when API key is not configured
                import openai
                # Prepare the prompt for the LLM
                prompt = f"""
                You are an AI assistant for the AI-native Textbook on Physical AI & Humanoid Robotics.
                Answer the user's question based on the provided context.
                If the context doesn't contain enough information to answer the question, say so.

                Context:
                {context}

                Question: {query}

                Answer:
                """

                client = openai.OpenAI(api_key=openai_api_key)
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",  # In a real implementation, we'd use the appropriate model
                    messages=[
                        {"role": "system", "content": "You are an AI assistant for the AI-native Textbook on Physical AI & Humanoid Robotics. Answer questions based on the provided context. If the context doesn't contain enough information to answer the question, say so and provide general knowledge related to the topic."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=500,
                    temperature=0.7
                )

                response_text = response.choices[0].message.content.strip()
                confidence_score = min(1.0, len(context) / 1000)  # Simple confidence based on context length
            except Exception as e:
                # Handle any other errors during API call
                print(f"Error generating response: {e}")

                # Fallback response when API call fails
                if context:
                    # Try to provide a response based on the context without calling the LLM
                    intro_variants = [
                        f"Based on the provided context: {context[:500]}{'...' if len(context) > 500 else ''}\n\nQuestion: {query}\n\nI can see information about this topic in the textbook, but I need valid API keys to generate a detailed response.",
                        f"From the retrieved content: {context[:500]}{'...' if len(context) > 500 else ''}\n\nYour query: '{query}'\n\nThe system found relevant information but needs API access for a comprehensive answer.",
                        f"According to the textbook materials: {context[:500]}{'...' if len(context) > 500 else ''}\n\nRegarding '{query}':\n\nI found this content in the knowledge base, but API keys are needed for a full response.",
                        f"Here's what I found: {context[:500]}{'...' if len(context) > 500 else ''}\n\nFor your question '{query}':\n\nThis content is relevant, but I need API access to generate a complete answer."
                    ]
                    # Use a hash of the query to select a different variant for each unique query
                    variant_index = hash(query) % len(intro_variants)
                    response_text = intro_variants[variant_index]
                else:
                    # When no context is available, provide a more informative response
                    response_text = f"I searched the textbook knowledge base for information related to your query '{query}', but I couldn't find specific content that matches your question. The RAG system relies on properly indexed content to provide accurate answers. Try rephrasing your question or check if the content exists in the textbook modules."

                    # Enhance the response with more helpful information based on query keywords
                    if "ros" in query.lower() or "ros2" in query.lower():
                        response_text += "\n\nHowever, I can tell you that ROS (Robot Operating System) is a flexible framework for writing robot software. It provides libraries and tools to help create robot applications. ROS 2 is the next generation of ROS with improved features for security, real-time operation, and multi-robot systems."

                    elif "ai" in query.lower() or "robot" in query.lower():
                        response_text += "\n\nHowever, I can tell you that AI in robotics involves applying artificial intelligence techniques to enable robots to perceive, reason, plan, and act in complex environments. This includes areas like computer vision, natural language processing, and machine learning."

                    elif "navigation" in query.lower():
                        response_text += "\n\nHowever, I can tell you that navigation in robotics involves the ability of a robot to move autonomously from one location to another. This typically involves perception, mapping, path planning, and motion control components."

                    elif "perception" in query.lower() or "sensor" in query.lower():
                        response_text += "\n\nHowever, I can tell you that perception in robotics involves enabling robots to understand their environment through various sensors like cameras, lidar, and IMUs. This is a critical component for autonomous operation."

                    elif "machine learning" in query.lower() or "ml" in query.lower():
                        response_text += "\n\nHowever, I can tell you that machine learning in robotics involves training algorithms to recognize patterns, make decisions, and adapt to new situations. Common approaches include supervised learning, unsupervised learning, and reinforcement learning."

                    elif "computer vision" in query.lower() or "cv" in query.lower():
                        response_text += "\n\nHowever, I can tell you that computer vision in robotics enables robots to interpret and understand visual information from the world around them. This includes tasks like object detection, recognition, tracking, and scene understanding."

                    elif "control" in query.lower() or "motion planning" in query.lower():
                        response_text += "\n\nHowever, I can tell you that robot control involves algorithms and systems that determine how a robot moves and behaves. Motion planning focuses on finding collision-free paths for robots to navigate through their environment."

                    elif "hardware" in query.lower() or "actuator" in query.lower() or "sensor" in query.lower():
                        response_text += "\n\nHowever, I can tell you that hardware in robotics encompasses the physical components of robotic systems, including actuators, sensors, processors, and structural elements. These components work together to enable robots to interact with their environment."

                    elif "ethics" in query.lower() or "safety" in query.lower():
                        response_text += "\n\nHowever, I can tell you that ethics and safety in robotics are critical considerations that involve ensuring robots operate safely around humans and make ethical decisions. This includes fail-safe mechanisms, ethical programming, and human-robot interaction protocols."

                confidence_score = 0.5 if context else 0.0  # Lower confidence when using fallback
        else:
            # When no valid API key is available, use the context-based response
            if context:
                # Provide a response based on the retrieved context
                # Add more variation to the response to make it unique per query
                intro_variants = [
                    f"Based on the textbook content:\n\n{context[:800]}{'...' if len(context) > 800 else ''}\n\nQuestion: {query}\n\nThis information comes from the AI-native textbook on Physical AI & Humanoid Robotics. The system retrieved this relevant content based on your query.",
                    f"According to the textbook materials:\n\n{context[:800]}{'...' if len(context) > 800 else ''}\n\nRegarding your question about '{query}':\n\nThe RAG system found this relevant information in the knowledge base.",
                    f"From the textbook knowledge base:\n\n{context[:800]}{'...' if len(context) > 800 else ''}\n\nYour query: '{query}'\n\nThe system identified this content as relevant to your question.",
                    f"Here's what the textbook says:\n\n{context[:800]}{'...' if len(context) > 800 else ''}\n\nFor your question '{query}':\n\nThis content was retrieved as relevant by the RAG system."
                ]
                # Use a hash of the query to select a different variant for each unique query
                variant_index = hash(query) % len(intro_variants)
                response_text = intro_variants[variant_index]
                confidence_score = 0.8  # Higher confidence when we have relevant context from the knowledge base
            else:
                # When no context is available, provide a more informative response
                response_text = f"I searched the textbook knowledge base for information related to your query '{query}', but I couldn't find specific content that matches your question. The RAG system relies on properly indexed content to provide accurate answers. Try rephrasing your question or check if the content exists in the textbook modules."

                # Enhance the response with more helpful information based on query keywords
                if "ros" in query.lower() or "ros2" in query.lower():
                    response_text += "\n\nHowever, I can tell you that ROS (Robot Operating System) is a flexible framework for writing robot software. It provides libraries and tools to help create robot applications. ROS 2 is the next generation of ROS with improved features for security, real-time operation, and multi-robot systems."

                elif "ai" in query.lower() or "robot" in query.lower():
                    response_text += "\n\nHowever, I can tell you that AI in robotics involves applying artificial intelligence techniques to enable robots to perceive, reason, plan, and act in complex environments. This includes areas like computer vision, natural language processing, and machine learning."

                elif "navigation" in query.lower():
                    response_text += "\n\nHowever, I can tell you that navigation in robotics involves the ability of a robot to move autonomously from one location to another. This typically involves perception, mapping, path planning, and motion control components."

                elif "perception" in query.lower() or "sensor" in query.lower():
                    response_text += "\n\nHowever, I can tell you that perception in robotics involves enabling robots to understand their environment through various sensors like cameras, lidar, and IMUs. This is a critical component for autonomous operation."

                elif "machine learning" in query.lower() or "ml" in query.lower():
                    response_text += "\n\nHowever, I can tell you that machine learning in robotics involves training algorithms to recognize patterns, make decisions, and adapt to new situations. Common approaches include supervised learning, unsupervised learning, and reinforcement learning."

                elif "computer vision" in query.lower() or "cv" in query.lower():
                    response_text += "\n\nHowever, I can tell you that computer vision in robotics enables robots to interpret and understand visual information from the world around them. This includes tasks like object detection, recognition, tracking, and scene understanding."

                elif "control" in query.lower() or "motion planning" in query.lower():
                    response_text += "\n\nHowever, I can tell you that robot control involves algorithms and systems that determine how a robot moves and behaves. Motion planning focuses on finding collision-free paths for robots to navigate through their environment."

                elif "hardware" in query.lower() or "actuator" in query.lower() or "sensor" in query.lower():
                    response_text += "\n\nHowever, I can tell you that hardware in robotics encompasses the physical components of robotic systems, including actuators, sensors, processors, and structural elements. These components work together to enable robots to interact with their environment."

                elif "ethics" in query.lower() or "safety" in query.lower():
                    response_text += "\n\nHowever, I can tell you that ethics and safety in robotics are critical considerations that involve ensuring robots operate safely around humans and make ethical decisions. This includes fail-safe mechanisms, ethical programming, and human-robot interaction protocols."

                confidence_score = 0.3  # Lower confidence when no relevant context found

        # Ensure response_text is not None
        if not response_text:
            response_text = "I couldn't generate a response for your query. Please try again or check your connection."

        # Create and return the chatbot response
        response_data = ChatbotResponseCreate(
            query_id=created_query.id if created_query else str(uuid.uuid4()),  # Use a new ID if query wasn't saved
            response_text=response_text,
            source_chunks=source_chunks,
            confidence_score=confidence_score,
            metadata={"context_length": len(context) if context else 0}
        )

        return self.create_chatbot_response(response_data)

    def get_chat_history(self, session_id: str) -> List[dict]:
        """Get chat history for a session"""
        # Get all queries for the session
        queries = self.db.query(UserQueryDB).filter(UserQueryDB.session_id == session_id).all()

        history = []
        for query in queries:
            # Get the corresponding response
            response = self.db.query(ChatbotResponseDB).filter(ChatbotResponseDB.query_id == query.id).first()

            history.append({
                "query_id": query.id,
                "query": query.query_text,
                "response": response.response_text if response else "No response generated",
                "timestamp": query.timestamp.isoformat()
            })

        # Sort by timestamp
        history.sort(key=lambda x: x["timestamp"])

        return history