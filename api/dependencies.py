"""
API Dependencies
================
Shared dependencies for FastAPI endpoints including authentication and database sessions.
"""

from typing import Generator, Optional
from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from config.settings import get_settings
from database.connection import SessionLocal


settings = get_settings()


def get_db() -> Generator[Session, None, None]:
    """
    Database session dependency.
    
    Yields:
        Database session that will be closed after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def verify_api_key() -> Optional[str]:
    """No-op API key verifier: returns None and disables auth enforcement.

    This function intentionally disables API key checks to allow testing
    without authentication. Endpoints that depend on `verify_api_key`
    will continue to work but will not enforce a key.
    """
    return None


def optional_api_key() -> Optional[str]:
    """No-op optional API key dependency for public endpoints.

    Always returns None and does not validate any header.
    """
    return None
