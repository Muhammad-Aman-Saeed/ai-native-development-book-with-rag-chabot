import logging
import sys
from datetime import datetime
from typing import Optional
from fastapi import HTTPException
import traceback
import json
from enum import Enum

class LogLevel(Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('app.log')
    ]
)

logger = logging.getLogger(__name__)

class CustomException(HTTPException):
    """Custom exception class for the application"""
    def __init__(self, status_code: int, detail: str, error_code: Optional[str] = None):
        super().__init__(status_code=status_code, detail=detail)
        self.error_code = error_code or f"ERROR_{status_code}"
        logger.error(f"CustomException: {self.error_code} - {detail}")

def log_error(error: Exception, context: str = ""):
    """Log an error with context and traceback"""
    error_msg = f"{context} - {str(error)}" if context else str(error)
    logger.error(f"{error_msg}\n{traceback.format_exc()}")
    return error_msg

def log_info(message: str, context: str = ""):
    """Log an info message with optional context"""
    msg = f"{context} - {message}" if context else message
    logger.info(msg)

def log_warning(message: str, context: str = ""):
    """Log a warning message with optional context"""
    msg = f"{context} - {message}" if context else message
    logger.warning(msg)

def log_debug(message: str, context: str = ""):
    """Log a debug message with optional context"""
    msg = f"{context} - {message}" if context else message
    logger.debug(msg)

def log_metric(name: str, value: float, tags: Optional[dict] = None):
    """Log a metric for monitoring purposes"""
    metric_data = {
        "type": "metric",
        "name": name,
        "value": value,
        "timestamp": datetime.utcnow().isoformat(),
        "tags": tags or {}
    }
    logger.info(json.dumps(metric_data))

def log_request(method: str, path: str, status_code: int, duration: float, user_id: Optional[str] = None):
    """Log API request for monitoring"""
    request_data = {
        "type": "request",
        "method": method,
        "path": path,
        "status_code": status_code,
        "duration_ms": duration,
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": user_id
    }
    logger.info(json.dumps(request_data))

def log_performance_event(event_name: str, duration: float, metadata: Optional[dict] = None):
    """Log performance events for monitoring"""
    perf_data = {
        "type": "performance",
        "event": event_name,
        "duration_ms": duration,
        "timestamp": datetime.utcnow().isoformat(),
        "metadata": metadata or {}
    }
    logger.info(json.dumps(perf_data))

def setup_logging():
    """Setup logging configuration"""
    # Already configured above, but this function can be used to adjust settings
    pass