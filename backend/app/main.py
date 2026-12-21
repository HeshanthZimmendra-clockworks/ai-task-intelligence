from fastapi import FastAPI

from app.api.v1.tasks import router as task_router
from app.core.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)


app.include_router(
    task_router,
    prefix="/api/v1"
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": settings.APP_NAME
    }