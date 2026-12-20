from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.session import get_db

router = APIRouter(prefix="/service", tags=["Service"])

@router.get("/ping")
def ping():
    return "pong"

@router.get("/app-status")
def app_status():
    return {
        "status": "UP & RUNNING",
        "service": "users"
    }

@router.get("/db-status")
def db_status(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "status": "UP & RUNNING",
        "service": "database"
    }
