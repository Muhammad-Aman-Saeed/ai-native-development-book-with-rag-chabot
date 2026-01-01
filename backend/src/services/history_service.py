from typing import List, Dict, Any
from sqlalchemy.orm import Session
from src.models.database import UserQueryDB, ChatbotResponseDB
from datetime import datetime


class HistoryService:
    def __init__(self, db: Session):
        self.db = db

    def get_session_history(self, session_id: str) -> List[Dict[str, Any]]:
        """
        Get chat history for a specific session
        """
        # Get all queries for the session
        queries = self.db.query(UserQueryDB).filter(UserQueryDB.session_id == session_id).order_by(UserQueryDB.timestamp).all()
        
        history = []
        for query in queries:
            # Get the corresponding response
            response = self.db.query(ChatbotResponseDB).filter(ChatbotResponseDB.query_id == query.id).first()
            
            history_item = {
                "query_id": query.id,
                "query": query.query_text,
                "response": response.response_text if response else "No response generated",
                "timestamp": query.timestamp.isoformat(),
                "query_type": query.query_type
            }
            
            if query.selected_text:
                history_item["selected_text"] = query.selected_text
            
            history.append(history_item)
        
        return history

    def get_all_sessions(self) -> List[str]:
        """
        Get all session IDs
        """
        results = self.db.query(UserQueryDB.session_id).distinct().all()
        return [result[0] for result in results if result[0]]

    def delete_session(self, session_id: str) -> bool:
        """
        Delete a session and all its history
        """
        # Delete all responses for queries in this session
        queries = self.db.query(UserQueryDB).filter(UserQueryDB.session_id == session_id).all()
        query_ids = [query.id for query in queries]
        
        if query_ids:
            self.db.query(ChatbotResponseDB).filter(ChatbotResponseDB.query_id.in_(query_ids)).delete()
        
        # Delete all queries in the session
        deleted_count = self.db.query(UserQueryDB).filter(UserQueryDB.session_id == session_id).delete()
        
        self.db.commit()
        
        return deleted_count > 0

    def delete_older_sessions(self, days: int) -> int:
        """
        Delete sessions older than specified number of days
        """
        from datetime import timedelta
        cutoff_date = datetime.utcnow() - timedelta(days=days)
        
        # Find old session IDs
        old_sessions = self.db.query(UserQueryDB.session_id).filter(
            UserQueryDB.timestamp < cutoff_date
        ).distinct().all()
        
        deleted_count = 0
        for session_result in old_sessions:
            session_id = session_result[0]
            if self.delete_session(session_id):
                deleted_count += 1
        
        return deleted_count

    def get_session_summary(self, session_id: str) -> Dict[str, Any]:
        """
        Get a summary of a session
        """
        history = self.get_session_history(session_id)
        
        if not history:
            return {
                "session_id": session_id,
                "message_count": 0,
                "first_message_time": None,
                "last_message_time": None
            }
        
        return {
            "session_id": session_id,
            "message_count": len(history),
            "first_message_time": history[0]["timestamp"],
            "last_message_time": history[-1]["timestamp"]
        }