from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from typing import Callable, Awaitable
from src.utils.logging import log_error
import traceback


class ErrorHandlingMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        async def handle_request(receive):
            request = Request(scope, receive)
            try:
                # Process the request
                response = await self.app(scope, receive, send)
                return response
            except HTTPException as e:
                # Log the HTTP exception
                log_error(e, f"HTTPException: {e.status_code}")
                return JSONResponse(
                    status_code=e.status_code,
                    content={
                        "error": {
                            "code": f"HTTP_{e.status_code}",
                            "message": e.detail
                        }
                    }
                )
            except Exception as e:
                # Log unexpected errors
                error_msg = log_error(e, "Unexpected error in middleware")
                return JSONResponse(
                    status_code=500,
                    content={
                        "error": {
                            "code": "INTERNAL_ERROR",
                            "message": "An internal server error occurred",
                            "details": error_msg
                        }
                    }
                )

        await handle_request(receive)