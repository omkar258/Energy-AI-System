"""
Setup Script for Energy AI System v2.0
======================================
Initializes database, creates necessary directories, and validates setup.

Usage:
    python setup.py
"""

import os
import sys
from pathlib import Path

def create_directories():
    """Create necessary directories for the system."""
    directories = [
        "data",
        "logs",
        "models/trained",
        "config",
        "utils",
        "database",
        "api",
        "tests"
    ]
    
    print("Creating directories...")
    for directory in directories:
        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)
        print(f"  ✓ {directory}")
    
    print()


def initialize_database():
    """Initialize the database with tables."""
    print("Initializing database...")
    
    try:
        from database.connection import init_database, db_manager
        
        # Initialize tables
        init_database()
        
        # Test connection
        if db_manager.health_check():
            print("  ✓ Database initialized successfully")
            print("  ✓ Database connection verified")
        else:
            print("  ✗ Database connection failed")
            return False
        
        print()
        return True
        
    except Exception as e:
        print(f"  ✗ Database initialization failed: {e}")
        print()
        return False


def check_env_file():
    """Check if .env file exists, if not create from template."""
    print("Checking environment configuration...")
    
    env_file = Path(".env")
    template_file = Path(".env.template")
    
    if not env_file.exists():
        if template_file.exists():
            print("  ! .env file not found")
            print(f"  → Creating .env from template...")
            
            # Copy template to .env
            env_file.write_text(template_file.read_text())
            print("  ✓ .env file created from template")
            print("  ! Please edit .env file with your settings")
        else:
            print("  ✗ Neither .env nor .env.template found")
            return False
    else:
        print("  ✓ .env file exists")
    
    print()
    return True


def validate_dependencies():
    """Validate that required packages are installed."""
    print("Validating dependencies...")
    
    required_packages = [
        "pandas",
        "numpy",
        "sklearn",
        "sqlalchemy",
        "pydantic",
        "pydantic_settings",
        "pythonjsonlogger",
        "statsmodels",
        "joblib"
    ]
    
    missing = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} - MISSING")
            missing.append(package)
    
    if missing:
        print()
        print("Missing packages detected!")
        print("Run: pip install -r requirements.txt")
        print()
        return False
    
    print()
    return True


def print_summary():
    """Print setup summary."""
    print("="*80)
    print("SETUP SUMMARY")
    print("="*80)
    print()
    print("✅ All setup tasks completed successfully!")
    print()
    print("Next steps:")
    print("  1. Review .env file and adjust settings if needed")
    print("  2. Run the system: python main.py")
    print("  3. Test new agents:")
    print("     - python agents/prediction_agent.py")
    print("     - python agents/alert_agent.py")
    print()
    print("Documentation:")
    print("  - README.md - Original documentation")
    print("  - IMPROVEMENTS.md - New features and capabilities")
    print()
    print("="*80)


def main():
    """Main setup function."""
    print()
    print("="*80)
    print("ENERGY AI SYSTEM v2.0 - SETUP")
    print("="*80)
    print()
    
    # Check dependencies first
    if not validate_dependencies():
        print("❌ Setup failed: Missing dependencies")
        print("Please install dependencies: pip install -r requirements.txt")
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Check/create .env
    if not check_env_file():
        print("⚠️  Warning: Environment configuration issue")
    
    # Initialize database
    if not initialize_database():
        print("❌ Setup failed: Database initialization error")
        sys.exit(1)
    
    # Print summary
    print_summary()


if __name__ == "__main__":
    main()
