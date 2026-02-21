"""
Enhanced Logging Utility
========================
Structured logging with JSON support and agent-aware formatting.

Author: AI System Architect
Purpose: Production-grade logging and monitoring
"""

import logging
import sys
import os
from datetime import datetime
from typing import Optional, Dict, Any
from pythonjsonlogger import jsonlogger
from pathlib import Path


class AgentLogger:
    """
    Enhanced logger for multi-agent system with structured logging support.
    
    Features:
    - JSON structured logging for production
    - Agent-aware log formatting
    - Automatic context enrichment
    - File and console output
    """
    
    def __init__(
        self,
        name: str,
        agent_name: Optional[str] = None,
        log_level: str = "INFO",
        log_format: str = "json",
        log_file: Optional[str] = None
    ):
        """
        Initialize the logger.
        
        Args:
            name: Logger name (usually __name__)
            agent_name: Name of the agent using this logger
            log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
            log_format: Format type ('json' or 'text')
            log_file: Optional file path for log output
        """
        self.logger = logging.getLogger(name)
        self.logger.setLevel(getattr(logging, log_level.upper()))
        self.agent_name = agent_name or name
        self.log_format = log_format
        
        # Prevent duplicate handlers
        if not self.logger.handlers:
            self._setup_handlers(log_file)
    
    def _setup_handlers(self, log_file: Optional[str] = None):
        """Set up logging handlers for console and file output."""
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.DEBUG)
        
        # File handler (if specified)
        if log_file:
            # Ensure log directory exists
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            
            file_handler = logging.FileHandler(log_file)
            file_handler.setLevel(logging.DEBUG)
        
        # Set formatter based on format type
        if self.log_format == "json":
            formatter = self._get_json_formatter()
        else:
            formatter = self._get_text_formatter()
        
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
        
        if log_file:
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)
    
    def _get_json_formatter(self) -> jsonlogger.JsonFormatter:
        """Get JSON formatter for structured logging."""
        return jsonlogger.JsonFormatter(
            '%(timestamp)s %(level)s %(agent)s %(message)s %(module)s %(funcName)s',
            rename_fields={
                "levelname": "level",
                "name": "logger",
                "timestamp": "timestamp"
            },
            json_ensure_ascii=False
        )
    
    def _get_text_formatter(self) -> logging.Formatter:
        """Get text formatter for human-readable logging."""
        return logging.Formatter(
            fmt='%(asctime)s | %(levelname)-8s | [%(agent)s] %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
    
    def _enrich_extra(self, extra: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Enrich log context with additional information.
        
        Args:
            extra: Additional context to include in log
            
        Returns:
            Enriched context dictionary
        """
        enriched = {
            'agent': self.agent_name,
            'timestamp': datetime.utcnow().isoformat()
        }
        
        if extra:
            enriched.update(extra)
        
        return enriched
    
    def debug(self, message: str, extra: Optional[Dict[str, Any]] = None):
        """Log debug message."""
        self.logger.debug(message, extra=self._enrich_extra(extra))
    
    def info(self, message: str, extra: Optional[Dict[str, Any]] = None):
        """Log info message."""
        self.logger.info(message, extra=self._enrich_extra(extra))
    
    def warning(self, message: str, extra: Optional[Dict[str, Any]] = None):
        """Log warning message."""
        self.logger.warning(message, extra=self._enrich_extra(extra))
    
    def error(self, message: str, extra: Optional[Dict[str, Any]] = None, exc_info: bool = False):
        """Log error message."""
        self.logger.error(message, extra=self._enrich_extra(extra), exc_info=exc_info)
    
    def critical(self, message: str, extra: Optional[Dict[str, Any]] = None, exc_info: bool = False):
        """Log critical message."""
        self.logger.critical(message, extra=self._enrich_extra(extra), exc_info=exc_info)
    
    def log_agent_start(self):
        """Log agent initialization."""
        self.info(f"{self.agent_name} initialized and ready", extra={'event': 'agent_start'})
    
    def log_agent_action(self, action: str, details: Optional[Dict[str, Any]] = None):
        """
        Log agent action with context.
        
        Args:
            action: Action being performed
            details: Additional action details
        """
        extra = {'event': 'agent_action', 'action': action}
        if details:
            extra.update(details)
        self.info(f"{self.agent_name} performing: {action}", extra=extra)
    
    def log_agent_result(self, action: str, success: bool, details: Optional[Dict[str, Any]] = None):
        """
        Log agent action result.
        
        Args:
            action: Action that was performed
            success: Whether action succeeded
            details: Additional result details
        """
        extra = {'event': 'agent_result', 'action': action, 'success': success}
        if details:
            extra.update(details)
        
        if success:
            self.info(f"{self.agent_name} completed: {action}", extra=extra)
        else:
            self.error(f"{self.agent_name} failed: {action}", extra=extra)
    
    def log_metric(self, metric_name: str, value: float, unit: Optional[str] = None):
        """
        Log a metric value.
        
        Args:
            metric_name: Name of the metric
            value: Metric value
            unit: Optional unit (e.g., 'MW', 'hours')
        """
        extra = {
            'event': 'metric',
            'metric_name': metric_name,
            'metric_value': value
        }
        if unit:
            extra['metric_unit'] = unit
        
        self.info(f"Metric: {metric_name} = {value} {unit or ''}", extra=extra)


def get_logger(
    name: str,
    agent_name: Optional[str] = None,
    log_level: Optional[str] = None,
    log_format: Optional[str] = None,
    log_file: Optional[str] = None
) -> AgentLogger:
    """
    Get or create a logger instance.
    
    Args:
        name: Logger name
        agent_name: Agent name for context
        log_level: Logging level (uses config default if None)
        log_format: Log format (uses config default if None)
        log_file: Log file path (uses config default if None)
        
    Returns:
        Configured AgentLogger instance
    """
    # Import here to avoid circular dependency
    try:
        from config.settings import settings
        log_level = log_level or settings.log_level
        log_format = log_format or settings.log_format
        log_file = log_file or settings.log_file
    except ImportError:
        log_level = log_level or "INFO"
        log_format = log_format or "text"
    
    return AgentLogger(
        name=name,
        agent_name=agent_name,
        log_level=log_level,
        log_format=log_format,
        log_file=log_file
    )


# Example usage
if __name__ == "__main__":
    logger = get_logger(__name__, agent_name="Test Agent")
    
    logger.log_agent_start()
    logger.info("This is an info message")
    logger.warning("This is a warning", extra={'additional': 'context'})
    logger.log_metric("peak_demand", 650.5, "MW")
    logger.log_agent_action("data_processing", {"records": 100})
    logger.log_agent_result("data_processing", success=True, details={"processed": 100})
