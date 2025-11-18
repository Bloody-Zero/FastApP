from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import time
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware

limiter = Limiter(key_func=get_remote_address)


def setup_security_middleware(app: FastAPI):
    # Rate limiting
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
    app.add_middleware(SlowAPIMiddleware)

    # SQL Injection protection middleware
    @app.middleware("http")
    async def sql_injection_protection(request: Request, call_next):
        # Basic SQL injection detection in query parameters
        sql_keywords = ["SELECT", "INSERT", "UPDATE", "DELETE", "DROP", "UNION", "OR", "AND"]

        for param in request.query_params.values():
            if any(keyword in param.upper() for keyword in sql_keywords):
                return JSONResponse(
                    status_code=400,
                    content={"detail": "Potential SQL injection detected"}
                )

        response = await call_next(request)
        return response

    # CSRF protection (for forms)
    @app.middleware("http")
    async def csrf_protection(request: Request, call_next):
        if request.method in ["POST", "PUT", "DELETE"]:
            # Check for CSRF token in headers for form submissions
            content_type = request.headers.get("content-type", "")
            if "application/x-www-form-urlencoded" in content_type or "multipart/form-data" in content_type:
                csrf_token = request.headers.get("x-csrf-token")
                if not csrf_token:
                    return JSONResponse(
                        status_code=403,
                        content={"detail": "CSRF token missing"}
                    )

        response = await call_next(request)
        return response