
from fastapi import FastAPI

app = FastAPI(
    title="AI Task Intelligence API",
    description="Backend API for our task management dashboard",
    version="1.0.0"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to AI Task Intelligence API",
        "status": "running"
    }
