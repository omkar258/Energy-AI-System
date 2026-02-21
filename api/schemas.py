"""
API Schemas
===========
Pydantic models for API request and response validation.
"""

from datetime import datetime
from typing import List, Optional, Dict, Any, Generic, TypeVar
from pydantic import BaseModel, Field, ConfigDict


# Generic type for paginated responses
T = TypeVar('T')


# ============================================================================
# Base Response Models
# ============================================================================

class HealthResponse(BaseModel):
    """Health check response."""
    status: str = Field(..., description="Service status")
    version: str = Field(..., description="API version")
    timestamp: datetime = Field(..., description="Current timestamp")
    database: str = Field(..., description="Database status")


class ErrorResponse(BaseModel):
    """Error response."""
    error: str = Field(..., description="Error type")
    message: str = Field(..., description="Error message")
    detail: Optional[Dict[str, Any]] = Field(None, description="Additional error details")


class PaginatedResponse(BaseModel, Generic[T]):
    """Paginated response wrapper."""
    items: List[T] = Field(..., description="List of items")
    total: int = Field(..., description="Total number of items")
    page: int = Field(..., description="Current page number")
    page_size: int = Field(..., description="Items per page")
    pages: int = Field(..., description="Total number of pages")


# ============================================================================
# Energy Data Models
# ============================================================================

class EnergyRecordCreate(BaseModel):
    """Schema for creating energy record."""
    date: datetime = Field(..., description="Date and time of the record")
    region: str = Field(..., min_length=1, max_length=100, description="Region name")
    demand_mw: float = Field(..., gt=0, description="Energy demand in MW")


class EnergyRecordResponse(BaseModel):
    """Schema for energy record response."""
    id: int
    date: datetime
    region: str
    demand_mw: float
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class EnergyStatsResponse(BaseModel):
    """Schema for energy statistics."""
    total_records: int
    regions: List[str]
    date_range: Dict[str, datetime]
    peak_demand: Dict[str, Any]
    average_demand: float
    total_demand: float


# ============================================================================
# Outage Data Models
# ============================================================================

class OutageRecordCreate(BaseModel):
    """Schema for creating outage record."""
    region: str = Field(..., min_length=1, max_length=100)
    outage_count: int = Field(..., ge=0)
    total_duration_hours: float = Field(..., ge=0)
    individual_durations: Optional[List[float]] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    cause: Optional[str] = Field(None, max_length=500)
    affected_customers: Optional[int] = Field(None, ge=0)


class OutageRecordResponse(BaseModel):
    """Schema for outage record response."""
    id: int
    region: str
    outage_count: int
    total_duration_hours: float
    individual_durations: Optional[List[float]]
    start_date: Optional[datetime]
    end_date: Optional[datetime]
    cause: Optional[str]
    affected_customers: Optional[int]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class OutageStatsResponse(BaseModel):
    """Schema for outage statistics."""
    total_outages: int
    regions_affected: int
    total_duration_hours: float
    average_duration_hours: float
    most_affected_region: Dict[str, Any]


# ============================================================================
# Analysis Models
# ============================================================================

class AnalysisRequest(BaseModel):
    """Request to run comprehensive analysis."""
    include_predictions: bool = Field(True, description="Include ML predictions")
    include_alerts: bool = Field(True, description="Generate alerts")
    forecast_days: int = Field(7, ge=1, le=30, description="Number of days to forecast")


class AnalysisResultsResponse(BaseModel):
    """Analysis results response."""
    run_id: int
    run_type: str
    status: str
    peak_demand_mw: Optional[float]
    peak_region: Optional[str]
    total_outages: Optional[int]
    alerts_generated: int
    execution_time_seconds: Optional[float]
    started_at: datetime
    completed_at: Optional[datetime]
    summary: Dict[str, Any]

    model_config = ConfigDict(from_attributes=True)


# ============================================================================
# Prediction Models
# ============================================================================

class ForecastRequest(BaseModel):
    """Request for demand forecasting."""
    region: Optional[str] = Field(None, description="Specific region (or all if None)")
    forecast_days: int = Field(7, ge=1, le=30, description="Number of days to forecast")


class PredictionResponse(BaseModel):
    """Prediction response."""
    id: int
    prediction_type: str
    region: str
    predicted_date: datetime
    predicted_value: float
    confidence_lower: Optional[float]
    confidence_upper: Optional[float]
    model_version: Optional[str]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AnomalyDetectionRequest(BaseModel):
    """Request for anomaly detection."""
    contamination: float = Field(0.1, ge=0.01, le=0.5, description="Expected anomaly proportion")
    min_severity: str = Field("medium", description="Minimum severity to report")


class AnomalyResponse(BaseModel):
    """Anomaly detection response."""
    date: datetime
    region: str
    demand_mw: float
    anomaly_score: float
    severity: str
    is_anomaly: bool
    context: Dict[str, Any]


# ============================================================================
# Alert Models
# ============================================================================

class AlertResponse(BaseModel):
    """Alert response."""
    id: int
    alert_type: str
    severity: str
    region: Optional[str]
    title: str
    message: str
    threshold_value: Optional[float]
    actual_value: Optional[float]
    is_resolved: bool
    resolved_at: Optional[datetime]
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class AlertResolveRequest(BaseModel):
    """Request to resolve an alert."""
    resolution_note: Optional[str] = Field(None, max_length=500)


class AlertStatsResponse(BaseModel):
    """Alert statistics response."""
    total_alerts: int
    active_alerts: int
    resolved_alerts: int
    by_severity: Dict[str, int]
    by_type: Dict[str, int]
    recent_alerts: List[AlertResponse]


# ============================================================================
# Report Models
# ============================================================================

class ReportGenerateRequest(BaseModel):
    """Request to generate a report."""
    include_analysis: bool = Field(True)
    include_predictions: bool = Field(True)
    include_alerts: bool = Field(True)
    format: str = Field("json", description="Output format: json or text")


class ReportResponse(BaseModel):
    """Report response."""
    report_id: str
    generated_at: datetime
    summary: str
    insights: List[str]
    recommendations: List[str]
    metrics: Dict[str, Any]
    alerts: Optional[List[AlertResponse]]


# ============================================================================
# File Upload Models
# ============================================================================

class FileUploadResponse(BaseModel):
    """File upload response."""
    filename: str
    records_processed: int
    records_saved: int
    errors: List[str]
    processing_time_seconds: float
