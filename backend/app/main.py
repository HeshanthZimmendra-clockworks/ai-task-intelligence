import logging
import time
from contextlib import asynccontextmanager
from uuid import uuid4
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.api.v1 import tasks, auth, blockers, activities, dashboard
from app.core.config import settings
from app.core.errors import install_error_handlers
from app.core.logging import configure_logging
from app.db.database import engine, get_db
from app.schemas.errors import ErrorResponse
from app.api.v1 import tasks, auth, blockers, activities, dashboard, ai

configure_logging(settings.LOG_LEVEL)
logger = logging.getLogger("app.requests")


@asynccontextmanager
async def lifespan(app):
    yield
    engine.dispose()


app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION,
              debug=settings.DEBUG and settings.ENVIRONMENT == "development", lifespan=lifespan)
install_error_handlers(app)
for module in (tasks, auth, blockers, activities, dashboard, ai):
    app.include_router(module.router, prefix="/api/v1", responses={
        code: {"model": ErrorResponse} for code in (401, 403, 404, 409, 422, 500, 503)
    })



@app.middleware("http")
async def request_logging(request, call_next):
    request_id = str(uuid4())
    start = time.perf_counter()
    try:
        response = await call_next(request)
    except Exception as exc:
        response = await app.exception_handlers[Exception](request, exc)
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Content-Type-Options"] = "nosniff"
    logger.info("Request completed", extra={"request_id": request_id, "method": request.method,
        "status_code": response.status_code, "duration_ms": round((time.perf_counter() - start) * 1000, 2)})
    return response


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy", "application": settings.APP_NAME}


@app.get("/health/ready", tags=["Health"])
def readiness(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ready"}


# Wrap the entire ASGI app so error responses also receive CORS headers.
app.add_middleware(CORSMiddleware, allow_origins=settings.CORS_ORIGINS,
    allow_credentials=False, allow_methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"], expose_headers=["X-Request-ID"])
