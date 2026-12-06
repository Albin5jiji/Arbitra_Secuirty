from fastapi import FastAPI
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.database import engine

app = FastAPI(
    title="Arbitra Security",
    description="Cryptographic Evidence Provenance and Verification Platform",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to Arbitra Secuirty",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/health/db")
def database_health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status" : "healthy",
            "database" : "connected"
        }
    except SQLAlchemyError:
        return {
            "status" : "unhealthy",
            "database" : "disconnected"
        }