"""
Database Connection Management
==============================
Handles database connections, sessions, and initialization.

Author: AI System Architect
Purpose: Production-grade database management
"""

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool
from contextlib import contextmanager
from typing import Generator
import os

from database.models import Base
from config.settings import get_settings

settings = get_settings()


# Create database engine
def get_engine():
    """
    Create and return database engine.
    
    Returns:
        SQLAlchemy engine instance
    """
    database_url = settings.get_database_url()
    
    # Special configuration for SQLite
    if database_url.startswith("sqlite"):
        engine = create_engine(
            database_url,
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
            echo=settings.database_echo
        )
    else:
        # PostgreSQL or other databases
        engine = create_engine(
            database_url,
            echo=settings.database_echo,
            pool_pre_ping=True,
            pool_size=10,
            max_overflow=20
        )
    
    return engine


# Create SessionLocal class
engine = get_engine()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def init_database():
    """
    Initialize database - create all tables.
    
    Should be called once at application startup.
    """
    Base.metadata.create_all(bind=engine)
    print(f"Database initialized at: {settings.database_url}")


def drop_database():
    """
    Drop all database tables.
    
    WARNING: This will delete all data!
    Use only for testing or development.
    """
    Base.metadata.drop_all(bind=engine)
    print("Database tables dropped")


def get_db() -> Generator[Session, None, None]:
    """
    Get database session.
    
    Use as dependency injection in FastAPI:
        @app.get("/items")
        def get_items(db: Session = Depends(get_db)):
            ...
    
    Yields:
        Database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@contextmanager
def get_db_context() -> Generator[Session, None, None]:
    """
    Get database session as context manager.
    
    Usage:
        with get_db_context() as db:
            db.query(Model).all()
    
    Yields:
        Database session
    """
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


class DatabaseManager:
    """
    Database manager for handling CRUD operations.
    
    Provides high-level interface for database operations.
    """
    
    def __init__(self):
        """Initialize database manager."""
        self.engine = engine
        self.SessionLocal = SessionLocal
    
    def create_session(self) -> Session:
        """
        Create new database session.
        
        Returns:
            New database session
        """
        return self.SessionLocal()
    
    def init_db(self):
        """Initialize database tables."""
        init_database()
    
    def drop_db(self):
        """Drop all database tables."""
        drop_database()
    
    def reset_db(self):
        """Reset database - drop and recreate all tables."""
        self.drop_db()
        self.init_db()
        print("Database reset completed")
    
    @contextmanager
    def session_scope(self) -> Generator[Session, None, None]:
        """
        Provide transactional scope for database operations.
        
        Yields:
            Database session with automatic commit/rollback
        """
        session = self.create_session()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()
    
    def health_check(self) -> bool:
        """
        Check database connection health.
        
        Returns:
            True if database is accessible, False otherwise
        """
        try:
            with self.session_scope() as session:
                session.execute(text("SELECT 1"))
            return True
        except Exception as e:
            print(f"Database health check failed: {e}")
            return False


# Global database manager instance
db_manager = DatabaseManager()


# Example usage
if __name__ == "__main__":
    print("Initializing database...")
    init_database()
    
    print("\nTesting database connection...")
    if db_manager.health_check():
        print("✓ Database connection successful")
    else:
        print("✗ Database connection failed")
    
    print("\nDatabase setup complete!")
