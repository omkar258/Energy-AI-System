"""
Run API Server
==============
Startup script for the Energy AI System REST API.

Usage:
    python run_api.py              # Start with default settings
    python run_api.py --production # Start in production mode
    python run_api.py --port 9000  # Start on custom port
"""

import argparse
import uvicorn
from config.settings import get_settings


def main():
    """Start the API server."""
    parser = argparse.ArgumentParser(description="Start Energy AI System API server")
    parser.add_argument(
        "--host",
        type=str,
        default=None,
        help="Host to bind to (default: from settings)"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=None,
        help="Port to bind to (default: from settings)"
    )
    parser.add_argument(
        "--reload",
        action="store_true",
        default=None,
        help="Enable auto-reload on code changes"
    )
    parser.add_argument(
        "--production",
        action="store_true",
        help="Run in production mode (disable reload, set workers)"
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=None,
        help="Number of worker processes"
    )
    
    args = parser.parse_args()
    settings = get_settings()
    
    # Determine configuration
    host = args.host or settings.api_host
    port = args.port or settings.api_port
    
    if args.production:
        reload = False
        workers = args.workers or 4
    else:
        reload = args.reload if args.reload is not None else settings.api_reload
        workers = 1
    
    print("="*80)
    print("ENERGY AI SYSTEM - REST API SERVER")
    print("="*80)
    print(f"Version: 2.5.0")
    print(f"Host: {host}")
    print(f"Port: {port}")
    print(f"Reload: {reload}")
    print(f"Workers: {workers}")
    print(f"")
    print(f"API Documentation: http://{host}:{port}/docs")
    print(f"ReDoc: http://{host}:{port}/redoc")
    print(f"Health Check: http://{host}:{port}/health")
    print("="*80)
    print("")
    
    # Start the server
    uvicorn.run(
        "api.main:app",
        host=host,
        port=port,
        reload=reload,
        workers=workers if not reload else 1,  # Workers don't work with reload
        log_level="info"
    )


if __name__ == "__main__":
    main()
