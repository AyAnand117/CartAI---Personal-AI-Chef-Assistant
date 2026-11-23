from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.database import get_db

from app.core.config import settings

router = APIRouter()

@router.get("/health",tags=["Health"])
async def health():
    """
    Check weather the app API is running or not.
    """

    return {
        "Status": "Healthy",
        "Application": settings.APP_NAME,
        "Version": settings.APP_VERSION,
        "Environment": settings.APP_ENV
    }

@router.get("/health/database", tags=["Health"])
def database_health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected"
        }
    except Exception as exc:
        raise HTTPException(
            status_code = 503,
            detail = "Database connection failed"
        ) from exc