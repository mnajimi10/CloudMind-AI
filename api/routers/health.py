
import logging

from fastapi import APIRouter, HTTPException

from pipeline.db import get_connection


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get("")
def health_check():
    return {
        "status": "healthy",
        "application": "CloudMind AI API",
    }


@router.get("/database")
def database_health_check():
    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT 1")
        cursor.fetchone()

        return {
            "status": "healthy",
            "database": "connected",
        }

    except Exception:
        logger.exception("PostgreSQL health check failed")

        raise HTTPException(
            status_code=503,
            detail="Database is unavailable.",
        )

    finally:
        if cursor:
            cursor.close()

        if connection:
            connection.close()
