"""
Database Models
===============
SQLAlchemy models for persisting energy consumption and outage data.

Author: AI System Architect
Purpose: Production-grade data persistence
"""

from sqlalchemy import Column, Integer, Float, String, DateTime, JSON, ForeignKey, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class EnergyConsumption(Base):
    """
    Energy consumption records table.
    Stores time-series energy demand data by region.
    """
    __tablename__ = "energy_consumption"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, nullable=False, index=True)
    region = Column(String(100), nullable=False, index=True)
    demand_mw = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Indexes for efficient querying
    __table_args__ = (
        Index('idx_date_region', 'date', 'region'),
    )
    
    def __repr__(self):
        return f"<EnergyConsumption(date={self.date}, region={self.region}, demand={self.demand_mw} MW)>"
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'id': self.id,
            'date': self.date.isoformat() if self.date else None,
            'region': self.region,
            'demand_mw': self.demand_mw,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Outage(Base):
    """
    Outage records table.
    Stores information about power outages by region.
    """
    __tablename__ = "outages"
    
    id = Column(Integer, primary_key=True, index=True)
    region = Column(String(100), nullable=False, index=True)
    outage_count = Column(Integer, nullable=False)
    total_duration_hours = Column(Float, nullable=False)
    individual_durations = Column(JSON)  # List of individual outage durations
    start_date = Column(DateTime, nullable=True)
    end_date = Column(DateTime, nullable=True)
    cause = Column(String(500), nullable=True)
    affected_customers = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Indexes for efficient querying
    __table_args__ = (
        Index('idx_region_date', 'region', 'start_date'),
    )
    
    def __repr__(self):
        return f"<Outage(region={self.region}, count={self.outage_count}, duration={self.total_duration_hours}h)>"
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'id': self.id,
            'region': self.region,
            'outage_count': self.outage_count,
            'total_duration_hours': self.total_duration_hours,
            'individual_durations': self.individual_durations,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'cause': self.cause,
            'affected_customers': self.affected_customers,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Prediction(Base):
    """
    ML predictions table.
    Stores forecasted energy demand and anomaly detections.
    """
    __tablename__ = "predictions"
    
    id = Column(Integer, primary_key=True, index=True)
    prediction_type = Column(String(50), nullable=False)  # 'forecast', 'anomaly'
    region = Column(String(100), nullable=False, index=True)
    predicted_date = Column(DateTime, nullable=False, index=True)
    predicted_value = Column(Float, nullable=False)
    confidence_lower = Column(Float, nullable=True)  # Lower confidence interval
    confidence_upper = Column(Float, nullable=True)  # Upper confidence interval
    model_version = Column(String(50), nullable=True)
    additional_metadata = Column(JSON, nullable=True)  # Additional prediction metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    
    __table_args__ = (
        Index('idx_type_region_date', 'prediction_type', 'region', 'predicted_date'),
    )
    
    def __repr__(self):
        return f"<Prediction(type={self.prediction_type}, region={self.region}, value={self.predicted_value})>"
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'id': self.id,
            'prediction_type': self.prediction_type,
            'region': self.region,
            'predicted_date': self.predicted_date.isoformat() if self.predicted_date else None,
            'predicted_value': self.predicted_value,
            'confidence_lower': self.confidence_lower,
            'confidence_upper': self.confidence_upper,
            'model_version': self.model_version,
            'additional_metadata': self.additional_metadata,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class Alert(Base):
    """
    Alerts table.
    Stores system alerts and notifications.
    """
    __tablename__ = "alerts"
    
    id = Column(Integer, primary_key=True, index=True)
    alert_type = Column(String(50), nullable=False)  # 'peak_demand', 'outage', 'anomaly'
    severity = Column(String(20), nullable=False)  # 'low', 'medium', 'high', 'critical'
    region = Column(String(100), nullable=True, index=True)
    title = Column(String(200), nullable=False)
    message = Column(String(1000), nullable=False)
    threshold_value = Column(Float, nullable=True)
    actual_value = Column(Float, nullable=True)
    is_resolved = Column(Integer, default=0)  # 0: active, 1: resolved
    resolved_at = Column(DateTime, nullable=True)
    additional_metadata = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    __table_args__ = (
        Index('idx_type_severity', 'alert_type', 'severity'),
        Index('idx_resolved_created', 'is_resolved', 'created_at'),
    )
    
    def __repr__(self):
        return f"<Alert(type={self.alert_type}, severity={self.severity}, resolved={bool(self.is_resolved)})>"
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'id': self.id,
            'alert_type': self.alert_type,
            'severity': self.severity,
            'region': self.region,
            'title': self.title,
            'message': self.message,
            'threshold_value': self.threshold_value,
            'actual_value': self.actual_value,
            'is_resolved': bool(self.is_resolved),
            'resolved_at': self.resolved_at.isoformat() if self.resolved_at else None,
            'additional_metadata': self.additional_metadata,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class AnalysisRun(Base):
    """
    Analysis runs table.
    Stores metadata about each analysis execution.
    """
    __tablename__ = "analysis_runs"
    
    id = Column(Integer, primary_key=True, index=True)
    run_type = Column(String(50), nullable=False)  # 'comprehensive', 'prediction', 'alert'
    status = Column(String(20), nullable=False)  # 'started', 'completed', 'failed'
    records_processed = Column(Integer, default=0)
    peak_demand_mw = Column(Float, nullable=True)
    peak_region = Column(String(100), nullable=True)
    total_outages = Column(Integer, nullable=True)
    alerts_generated = Column(Integer, default=0)
    execution_time_seconds = Column(Float, nullable=True)
    error_message = Column(String(1000), nullable=True)
    additional_metadata = Column(JSON, nullable=True)
    started_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
    
    def __repr__(self):
        return f"<AnalysisRun(type={self.run_type}, status={self.status}, time={self.execution_time_seconds}s)>"
    
    def to_dict(self):
        """Convert to dictionary."""
        return {
            'id': self.id,
            'run_type': self.run_type,
            'status': self.status,
            'records_processed': self.records_processed,
            'peak_demand_mw': self.peak_demand_mw,
            'peak_region': self.peak_region,
            'total_outages': self.total_outages,
            'alerts_generated': self.alerts_generated,
            'execution_time_seconds': self.execution_time_seconds,
            'error_message': self.error_message,
            'additional_metadata': self.additional_metadata,
            'started_at': self.started_at.isoformat() if self.started_at else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }
