# Energy AI System - API Guide

## 🚀 Version 2.5.0 - REST API

A production-ready REST API for the Energy AI System, providing HTTP endpoints for energy consumption analysis, outage tracking, ML predictions, and intelligent alerting.

---

## 📋 Table of Contents

- [Quick Start](#quick-start)
- [Authentication](#authentication)
- [API Endpoints](#api-endpoints)
  - [Health & Status](#health--status)
  - [Energy Data](#energy-data)
  - [Outage Data](#outage-data)
  - [Analysis](#analysis)
  - [Predictions](#predictions)
  - [Alerts](#alerts)
- [Request/Response Examples](#requestresponse-examples)
- [Error Handling](#error-handling)
- [Rate Limiting](#rate-limiting)

---

## 🏁 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy template and edit
copy .env.template .env

# Set API key (optional, for authentication)
# Edit .env and set: API_KEY=your-secret-key
```

### 3. Start the API Server

```bash
# Development mode (with auto-reload)
python run_api.py

# Production mode
python run_api.py --production

# Custom port
python run_api.py --port 9000
```

### 4. Access Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

---

## 🔐 Authentication

### API Key Authentication

Some endpoints require API key authentication via the `X-API-Key` header.

**Protected Endpoints** (require API key):
- File uploads (`POST /api/v1/energy/upload`, `POST /api/v1/outages/upload`)
- Analysis runs (`POST /api/v1/analysis/run`)
- Predictions (`POST /api/v1/predictions/*`)
- Alert modifications (`PATCH /api/v1/alerts/{id}/resolve`)

**Public Endpoints** (no API key required):
- Health check
- Get energy/outage records
- Get statistics
- View alerts

### Example with API Key

```bash
curl -H "X-API-Key: your-secret-key" \
     http://localhost:8000/api/v1/energy/upload
```

```python
import requests

headers = {"X-API-Key": "your-secret-key"}
response = requests.get("http://localhost:8000/api/v1/alerts/active", headers=headers)
```

---

## 📡 API Endpoints

### Health & Status

#### `GET /` - Root Endpoint
Returns API information.

**Response:**
```json
{
  "name": "Energy AI System API",
  "version": "2.5.0",
  "status": "operational",
  "documentation": "/docs",
  "health_check": "/health"
}
```

#### `GET /health` - Health Check
Check system health and database connectivity.

**Response:**
```json
{
  "status": "healthy",
  "version": "2.5.0",
  "timestamp": "2026-02-03T20:00:00",
  "database": "healthy"
}
```

---

### Energy Data

#### `POST /api/v1/energy/upload` 🔒
Upload energy consumption data via CSV file.

**Required Header:** `X-API-Key`

**CSV Format:**
```csv
date,region,demand_mw
2023-12-25T00:00:00,North,450.5
2023-12-25T01:00:00,South,380.2
```

**cURL Example:**
```bash
curl -X POST \
  -H "X-API-Key: your-secret-key" \
  -F "file=@energy_data.csv" \
  http://localhost:8000/api/v1/energy/upload
```

**Response:**
```json
{
  "filename": "energy_data.csv",
  "records_processed": 24,
  "records_saved": 24,
  "errors": [],
  "processing_time_seconds": 0.123
}
```

#### `GET /api/v1/energy/records` - Get Energy Records
Retrieve energy records with pagination and filtering.

**Query Parameters:**
- `page` (int, default=1): Page number
- `page_size` (int, default=50): Items per page
- `region` (string, optional): Filter by region

**Example:**
```bash
curl "http://localhost:8000/api/v1/energy/records?page=1&page_size=10&region=North"
```

**Response:**
```json
{
  "items": [
    {
      "id": 1,
      "date": "2023-12-25T00:00:00",
      "region": "North",
      "demand_mw": 450.5,
      "created_at": "2026-02-03T20:00:00"
    }
  ],
  "total": 24,
  "page": 1,
  "page_size": 10,
  "pages": 3
}
```

#### `GET /api/v1/energy/peak` - Get Peak Demand
Identify peak energy demand.

**Response:**
```json
{
  "peak_demand_mw": 650.5,
  "date": "2023-12-31T00:00:00",
  "region": "North",
  "record_id": 42
}
```

#### `GET /api/v1/energy/stats` - Get Energy Statistics
Comprehensive energy consumption statistics.

**Response:**
```json
{
  "total_records": 24,
  "regions": ["North", "South", "East", "West"],
  "date_range": {
    "start": "2023-12-25T00:00:00",
    "end": "2023-12-31T00:00:00"
  },
  "peak_demand": {
    "value_mw": 650.5,
    "date": "2023-12-31T00:00:00",
    "region": "North"
  },
  "average_demand": 465.3,
  "total_demand": 11167.2
}
```

---

### Outage Data

#### `POST /api/v1/outages/upload` 🔒
Upload outage data via JSON file.

**Required Header:** `X-API-Key`

**JSON Format:**
```json
{
  "outages": [
    {
      "region": "North",
      "outage_count": 2,
      "total_duration_hours": 2.0,
      "individual_durations": [1.0, 1.0],
      "start_date": "2023-12-25T10:00:00",
      "end_date": "2023-12-25T12:00:00",
      "cause": "Equipment failure",
      "affected_customers": 5000
    }
  ]
}
```

#### `GET /api/v1/outages/records` - Get Outage Records
Retrieve outage records, optionally filtered by region.

**Query Parameters:**
- `region` (string, optional): Filter by region

#### `GET /api/v1/outages/stats` - Get Outage Statistics
Comprehensive outage statistics.

**Response:**
```json
{
  "total_outages": 4,
  "regions_affected": 3,
  "total_duration_hours": 8.5,
  "average_duration_hours": 2.83,
  "most_affected_region": {
    "region": "South",
    "duration_hours": 5.0,
    "count": 1
  }
}
```

---

### Analysis

#### `POST /api/v1/analysis/run` 🔒
Run comprehensive system analysis.

**Required Header:** `X-API-Key`

**Request Body:**
```json
{
  "include_predictions": true,
  "include_alerts": true,
  "forecast_days": 7
}
```

**Python Example:**
```python
import requests

headers = {"X-API-Key": "your-secret-key"}
payload = {
    "include_predictions": True,
    "include_alerts": True,
    "forecast_days": 7
}

response = requests.post(
    "http://localhost:8000/api/v1/analysis/run",
    json=payload,
    headers=headers
)

results = response.json()
print(f"Run ID: {results['run_id']}")
print(f"Peak Demand: {results['peak_demand']}")
```

**Response:**
```json
{
  "run_id": 1,
  "peak_demand": {
    "value_mw": 650.5,
    "date": "2023-12-31T00:00:00",
    "region": "North"
  },
  "outages": {
    "total_count": 4,
    "regions_affected": 3,
    "most_affected": "South"
  },
  "predictions": {
    "forecasts_generated": 28,
    "anomalies_detected": 3
  },
  "alerts": {
    "generated": 5
  },
  "execution_time_seconds": 1.234
}
```

#### `GET /api/v1/analysis/results/{run_id}` - Get Analysis Results
Retrieve results from a specific analysis run.

#### `GET /api/v1/analysis/history` - Get Analysis History
Get history of recent analysis runs.

**Query Parameters:**
- `limit` (int, default=10): Number of runs to return

---

### Predictions

#### `POST /api/v1/predictions/forecast` 🔒
Generate demand forecasts.

**Required Header:** `X-API-Key`

**Request Body:**
```json
{
  "region": "North",
  "forecast_days": 7
}
```

**Response:**
```json
{
  "forecasts": [
    {
      "date": "2024-01-01T00:00:00",
      "region": "North",
      "demand_mw": 620.5,
      "confidence_lower": 590.2,
      "confidence_upper": 650.8
    }
  ],
  "count": 7
}
```

#### `POST /api/v1/predictions/anomalies` 🔒
Detect anomalies in energy data.

**Required Header:** `X-API-Key`

**Request Body:**
```json
{
  "contamination": 0.1,
  "min_severity": "medium"
}
```

**Response:**
```json
{
  "anomalies": [
    {
      "date": "2023-12-28T00:00:00",
      "region": "West",
      "demand_mw": 395.6,
      "anomaly_score": -0.85,
      "severity": "critical",
      "is_anomaly": true,
      "context": {
        "regional_avg": 460.2,
        "deviation_pct": -14.0
      }
    }
  ],
  "count": 3
}
```

#### `GET /api/v1/predictions/latest` - Get Latest Predictions
Retrieve latest predictions from database.

**Query Parameters:**
- `limit` (int, default=10): Number of predictions
- `prediction_type` (string, optional): Filter by 'forecast' or 'anomaly'

---

### Alerts

#### `GET /api/v1/alerts/active` - Get Active Alerts
Retrieve all active (unresolved) alerts.

**Response:**
```json
[
  {
    "id": 1,
    "alert_type": "peak_demand",
    "severity": "medium",
    "region": "North",
    "title": "Peak Demand Alert - North",
    "message": "Energy demand in North has exceeded threshold...",
    "threshold_value": 600.0,
    "actual_value": 650.5,
    "is_resolved": false,
    "resolved_at": null,
    "created_at": "2023-12-31T00:00:00"
  }
]
```

#### `GET /api/v1/alerts/history` - Get Alert History
Retrieve alert history with optional filtering.

**Query Parameters:**
- `limit` (int, default=50): Number of alerts
- `severity` (string, optional): Filter by severity (low, medium, high, critical)

#### `PATCH /api/v1/alerts/{alert_id}/resolve` 🔒
Resolve an active alert.

**Required Header:** `X-API-Key`

**Request Body:**
```json
{
  "resolution_note": "Issue resolved by operator"
}
```

#### `GET /api/v1/alerts/stats` - Get Alert Statistics
Get comprehensive alert statistics.

**Response:**
```json
{
  "total_alerts": 10,
  "active_alerts": 5,
  "resolved_alerts": 5,
  "by_severity": {
    "critical": 2,
    "high": 2,
    "medium": 4,
    "low": 2
  },
  "by_type": {
    "peak_demand": 4,
    "outage_duration": 3,
    "anomaly": 3
  },
  "recent_alerts": [...]
}
```

---

## 💡 Request/Response Examples

### Python Example - Complete Workflow

```python
import requests

BASE_URL = "http://localhost:8000"
API_KEY = "your-secret-key"
headers = {"X-API-Key": API_KEY}

# 1. Check health
health = requests.get(f"{BASE_URL}/health").json()
print(f"API Status: {health['status']}")

# 2. Upload energy data
with open("energy_data.csv", "rb") as f:
    files = {"file": f}
    upload_response = requests.post(
        f"{BASE_URL}/api/v1/energy/upload",
        files=files,
        headers=headers
    ).json()
    print(f"Uploaded: {upload_response['records_saved']} records")

# 3. Get peak demand
peak = requests.get(f"{BASE_URL}/api/v1/energy/peak").json()
print(f"Peak: {peak['peak_demand_mw']} MW in {peak['region']}")

# 4. Run analysis
analysis_request = {
    "include_predictions": True,
    "include_alerts": True,
    "forecast_days": 7
}
analysis = requests.post(
    f"{BASE_URL}/api/v1/analysis/run",
    json=analysis_request,
    headers=headers
).json()
print(f"Analysis complete. Run ID: {analysis['run_id']}")

# 5. Get active alerts
alerts = requests.get(f"{BASE_URL}/api/v1/alerts/active").json()
print(f"Active alerts: {len(alerts)}")
```

### cURL Examples

```bash
# Get energy statistics
curl http://localhost:8000/api/v1/energy/stats

# Upload outage data
curl -X POST \
  -H "X-API-Key: your-secret-key" \
  -F "file=@outage_logs.json" \
  http://localhost:8000/api/v1/outages/upload

# Generate forecast
curl -X POST \
  -H "X-API-Key: your-secret-key" \
  -H "Content-Type: application/json" \
  -d '{"region": "North", "forecast_days": 7}' \
  http://localhost:8000/api/v1/predictions/forecast

# Resolve alert
curl -X PATCH \
  -H "X-API-Key: your-secret-key" \
  -H "Content-Type: application/json" \
  -d '{"resolution_note": "Fixed"}' \
  http://localhost:8000/api/v1/alerts/1/resolve
```

---

## ❌ Error Handling

### Error Response Format

```json
{
  "error": "Not Found",
  "message": "Energy record 123 not found",
  "detail": {
    "path": "/api/v1/energy/records/123"
  }
}
```

### HTTP Status Codes

- `200 OK` - Request successful
- `201 Created` - Resource created
- `400 Bad Request` - Invalid request data
- `401 Unauthorized` - Missing or invalid API key
- `404 Not Found` - Resource not found
- `429 Too Many Requests` - Rate limit exceeded
- `500 Internal Server Error` - Server error

---

## 🚦 Rate Limiting

The API implements rate limiting to prevent abuse:

- **Default Limit**: 60 requests per minute per IP
- **Headers Included**: `X-RateLimit-Remaining`, `X-RateLimit-Reset`

**Response when limit exceeded:**
```json
{
  "error": "Rate Limit Exceeded",
  "message": "Too many requests. Please try again later.",
  "detail": {
    "retry_after": 60
  }
}
```

---

## 🔧 Configuration

### Environment Variables

Key API configuration variables in `.env`:

```bash
# API Server
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=true

# Authentication
API_KEY_ENABLED=true
API_KEY=your-secret-key

# CORS (for web apps)
CORS_ORIGINS=["http://localhost:3000"]

# Rate Limiting
RATE_LIMIT_ENABLED=true
RATE_LIMIT_PER_MINUTE=60
```

---

## 📚 Additional Resources

- **Swagger UI**: http://localhost:8000/docs - Interactive API documentation
- **ReDoc**: http://localhost:8000/redoc - Alternative API documentation
- **Main README**: See `README.md` for system overview
- **Improvements**: See `IMPROVEMENTS.md` for version 2.0+ features

---

## 🤝 Integration Examples

### React/JavaScript Frontend

```javascript
const API_URL = 'http://localhost:8000';
const API_KEY = 'your-secret-key';

async function getActiveAlerts() {
  const response = await fetch(`${API_URL}/api/v1/alerts/active`, {
    headers: {
      'X-API-Key': API_KEY
    }
  });
  const alerts = await response.json();
  console.log(alerts);
}

async function runAnalysis() {
  const response = await fetch(`${API_URL}/api/v1/analysis/run`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-API-Key': API_KEY
    },
    body: JSON.stringify({
      include_predictions: true,
      include_alerts: true,
      forecast_days: 7
    })
  });
  const results = await response.json();
  return results;
}
```

---

## 🎉 Summary

The Energy AI System API provides:

✅ **20+ REST endpoints** for complete system access  
✅ **Auto-generated documentation** with Swagger/ReDoc  
✅ **File upload support** for CSV/JSON data  
✅ **ML-powered predictions** via API  
✅ **Real-time alerting** and monitoring  
✅ **Comprehensive statistics** and analytics  
✅ **Production-ready** with authentication and rate limiting  

**Ready to integrate with web apps, mobile apps, and external systems!**

---

*For questions or contributions, refer to the main README.md*
