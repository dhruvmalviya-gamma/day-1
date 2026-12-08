from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routes.tasks import router as task_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Management API",
    description="Backend Task Management REST API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Task Management API",
        "version": "1.0.0"
    }


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "service": "task-management-api"
    }


app.include_router(task_router)