import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from src.utils.logging import log_request, log_performance_event


class PerformanceMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        
        response = await call_next(request)
        
        process_time = time.time() - start_time
        formatted_process_time = "{0:.4f}".format(process_time * 1000)  # Convert to milliseconds
        
        # Log the request for monitoring
        log_request(
            method=request.method,
            path=request.url.path,
            status_code=response.status_code,
            duration=process_time * 1000,  # Convert to milliseconds
            user_id=request.headers.get("user-id")  # If available
        )
        
        # Add timing header to response
        response.headers["X-Process-Time"] = formatted_process_time
        
        # Log performance event
        log_performance_event(
            event_name=f"request_{request.method}_{request.url.path}",
            duration=process_time * 1000,  # Convert to milliseconds
            metadata={
                "method": request.method,
                "path": request.url.path,
                "status_code": response.status_code,
                "user_agent": request.headers.get("user-agent", ""),
                "content_length": response.headers.get("content-length", 0)
            }
        )
        
        return response


def add_performance_middleware(app):
    """Add performance monitoring middleware to the FastAPI application"""
    app.add_middleware(PerformanceMiddleware)