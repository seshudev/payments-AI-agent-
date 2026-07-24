from fastapi import FastAPI

from app.database import Base, engine
from app.routes import router


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(
    title="Payments AI Agent API",
    description="AI powered payment monitoring system"
)


# Register routes
app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Payments AI Agent API Running"
    }