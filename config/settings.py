"""
Configuration Settings for Energy AI System
============================================
Centralized configuration management with environment-based settings.

Author: AI System Architect
Purpose: Production-grade configuration management
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
import os


class Settings(BaseSettings):
    """
    Application settings with environment variable support.
    
    Environment variables can override these defaults.
    Example: DATABASE_URL=postgresql://localhost/energy will override database_url
    """
    
    # Application Settings
    app_name: str = "Energy AI System"
    app_version: str = "2.0.0"
    debug: bool = False
    environment: str = "development"  # development, staging, production
    
    # Database Settings
    database_url: str = "sqlite:///./data/energy_system.db"
    database_echo: bool = False  # Set to True to log SQL queries
    
    # API Settings
    api_host: str = "0.0.0.0"
    api_port: int = int(os.environ.get("PORT", "8000"))  # Cloud platforms inject PORT
    api_reload: bool = True  # Auto-reload on code changes (dev only)
    api_workers: int = 1
    
    # ML Model Settings
    ml_model_dir: str = "./models/trained"
    enable_predictions: bool = True
    forecast_horizon_days: int = 7
    anomaly_threshold: float = 1.5  # Standard deviations for anomaly detection
    
    # Alert Settings
    alert_enabled: bool = True
    alert_email_enabled: bool = False
    alert_smtp_host: Optional[str] = None
    alert_smtp_port: int = 587
    alert_email_from: Optional[str] = None
    alert_email_to: Optional[str] = None
    
    # Thresholds
    peak_demand_threshold_mw: float = 600.0
    outage_duration_threshold_hours: float = 3.0
    
    # Logging Settings
    log_level: str = "INFO"  # DEBUG, INFO, WARNING, ERROR, CRITICAL
    log_format: str = "json"  # json or text
    log_file: str = "./logs/energy_system.log"
    
    # Security Settings
    secret_key: str = "your-secret-key-change-in-production"
    api_key_enabled: bool = False
    api_key: Optional[str] = None  # Set in .env for authentication
    
    # CORS Settings
    cors_origins: list = ["http://localhost:3000", "http://localhost:8080"]  # Allowed origins
    cors_allow_credentials: bool = True
    cors_allow_methods: list = ["*"]
    cors_allow_headers: list = ["*"]
    
    # Rate Limiting
    rate_limit_enabled: bool = True
    rate_limit_per_minute: int = 60
    
    # Performance Settings
    cache_enabled: bool = True
    cache_ttl_seconds: int = 300
    max_workers: int = 4
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    def get_database_url(self) -> str:
        """Get the database URL, creating directory if needed."""
        if self.database_url.startswith("sqlite"):
            # Ensure data directory exists
            db_path = self.database_url.replace("sqlite:///", "")
            os.makedirs(os.path.dirname(db_path), exist_ok=True)
        return self.database_url


# Global settings instance
settings = Settings()


def get_settings() -> Settings:
    """Get application settings instance."""
    return settings


# Environment-specific configurations
class DevelopmentSettings(Settings):
    """Development environment settings."""
    environment: str = "development"
    debug: bool = True
    database_echo: bool = True
    api_reload: bool = True
    log_level: str = "DEBUG"


class ProductionSettings(Settings):
    """Production environment settings."""
    environment: str = "production"
    debug: bool = False
    database_echo: bool = False
    api_reload: bool = False
    log_level: str = "WARNING"
    api_workers: int = 4


def get_settings_for_environment(env: str) -> Settings:
    """
    Get settings for specific environment.
    
    Args:
        env: Environment name (development, production)
        
    Returns:
        Settings instance for the environment
    """
    if env.lower() == "production":
        return ProductionSettings()
    else:
        return DevelopmentSettings()
