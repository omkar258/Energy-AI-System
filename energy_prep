# Energy AI System — Complete Viva & Demonstration Guide

## 1. Project Title & Objective

**Title:** AI-Driven Decision Support System for Energy Consumption & Outage Analysis

**Objective:** Build a **Multi-Agent AI System** that autonomously ingests, analyzes, predicts, and reports on energy consumption data and power outage patterns — providing actionable decision support for energy grid management.

---

## 2. Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Language** | Python 3.13 | Core programming language |
| **AI/ML** | scikit-learn, statsmodels, numpy, pandas | ML predictions, anomaly detection, data processing |
| **Web Framework** | FastAPI + Uvicorn | REST API with auto-generated Swagger docs |
| **Database** | SQLAlchemy + SQLite | ORM-based data persistence |
| **Frontend** | HTML5, CSS3, JavaScript, Chart.js | Interactive dashboard with real-time charts |
| **PDF Reports** | ReportLab | Professional PDF report generation |
| **Config** | Pydantic Settings + `.env` | Type-safe configuration management |
| **Validation** | Pydantic v2 | Request/response schema validation |

---

## 3. System Architecture

```mermaid
graph TD
    A["📁 Raw Data<br/>(CSV, JSON, TXT)"] --> B["🤖 Data Agent"]
    B --> C["📊 Analysis Agent"]
    C --> D["📝 Report Agent"]
    D --> E["📄 Decision Support Report"]
    
    F["🌐 REST API<br/>(FastAPI)"] --> G["🧠 Prediction Agent<br/>(ML Models)"]
    F --> H["🚨 Alert Agent<br/>(Monitoring)"]
    F --> I["💾 Database<br/>(SQLAlchemy)"]
    F --> J["📊 Dashboard<br/>(HTML/JS)"]
    J --> K["📥 Download Reports<br/>(CSV/PDF)"]
```

### The 5 Autonomous Agents

| Agent | File | Role | Key Algorithms |
|---|---|---|---|
| **Data Agent** | `agents/data_agent.py` | Ingests CSV, JSON, and unstructured text; normalizes data | Regex NLP, pandas processing |
| **Analysis Agent** | `agents/analysis_agent.py` | Peak demand detection, outage analysis, regional statistics | Statistical analysis, threshold-based anomaly detection |
| **Report Agent** | `agents/report_agent.py` | Converts analytical results into human-readable reports | Natural Language Generation (NLG) templates |
| **Prediction Agent** | `agents/prediction_agent.py` | Forecasts future demand, detects anomalies | SARIMAX, GradientBoosting, Isolation Forest |
| **Alert Agent** | `agents/alert_agent.py` | Monitors thresholds, generates severity-based alerts | Threshold monitoring, deduplication, severity scoring |

---

## 4. Project Directory Structure

```
Energy-AI-System/
├── main.py                  # CLI orchestrator (Phase 1)
├── run_api.py               # API server entry point (Phase 2)
├── agents/                  # 🤖 All 5 AI agents
│   ├── data_agent.py        # Data ingestion & parsing
│   ├── analysis_agent.py    # Statistical analysis
│   ├── report_agent.py      # NLG report generation
│   ├── prediction_agent.py  # ML forecasting & anomaly detection
│   └── alert_agent.py       # Real-time alerting
├── api/                     # 🌐 REST API layer
│   ├── main.py              # FastAPI app with all endpoints
│   ├── services.py          # Business logic / service layer
│   └── schemas.py           # Pydantic request/response models
├── database/                # 💾 Persistence layer
│   ├── models.py            # SQLAlchemy ORM models
│   ├── database.py          # Engine & session management
│   └── repository.py        # CRUD operations (Repository pattern)
├── models/                  # 📦 Data models
│   └── data_models.py       # Dataclasses for inter-agent communication
├── config/                  # ⚙️ Configuration
│   └── settings.py          # Pydantic Settings with .env support
├── utils/                   # 🔧 Utilities
│   ├── pdf_report.py        # PDF report generator (ReportLab)
│   ├── data_normalizer.py   # Flexible column detection & normalization
│   └── logger.py            # Structured logging
├── static/                  # 🎨 Frontend
│   └── dashboard.html       # Single-page dashboard (HTML/CSS/JS)
├── data/                    # 📁 Data files
│   ├── energy_consumption.csv
│   ├── outage_logs.json
│   └── unstructured_report.txt
└── requirements.txt         # Dependencies
```

---

## 5. How the System Works (Data Flow)

### Mode 1: CLI Pipeline (`python main.py`)

```
Step 1: MultiAgentController initializes all 3 agents
Step 2: Data Agent → loads CSV, JSON, parses unstructured text (regex NLP)
Step 3: Analysis Agent → finds peak demand, analyzes outages
Step 4: Report Agent → generates natural language report with insights
Step 5: Output → Decision Support Report printed to console
```

### Mode 2: Web Dashboard (`python run_api.py`)

```
Step 1: FastAPI server starts at http://localhost:8000
Step 2: User opens /dashboard → loads the single-page app
Step 3: User uploads CSV/JSON → API stores in SQLite via SQLAlchemy
Step 4: User clicks "Run Analysis" → triggers full pipeline:
        → Prediction Agent generates forecasts (SARIMAX/GradientBoosting)
        → Alert Agent checks thresholds & generates alerts
        → Results stored in database
Step 5: User clicks "Download PDF Report" → ReportLab generates PDF
Step 6: Dashboard auto-refreshes with charts (Chart.js)
```

---

## 6. Key Features (What to Demonstrate)

### ✅ Feature 1: Multi-Source Data Ingestion
- **CSV** energy consumption data (date, region, demand_mw)
- **JSON** outage logs (region, outage_count, duration)
- **Unstructured text** parsing using regex to extract dates, regions, durations

### ✅ Feature 2: ML-Powered Predictions
- **SARIMAX** time-series forecasting with weekly seasonality `(1,1,1)(1,0,1,7)`
- **GradientBoostingRegressor** with lag features as fallback
- **Isolation Forest** for anomaly detection with severity scoring
- Confidence intervals on all forecasts

### ✅ Feature 3: Intelligent Alerting
- Threshold-based alerts (peak demand > 600 MW, outage > 3 hours)
- 4 severity levels: low, medium, high, critical
- Alert deduplication to avoid flooding
- Regional load imbalance detection

### ✅ Feature 4: Interactive Dashboard
- Real-time KPI cards (Peak Demand, Records, Outages, Active Alerts)
- Per-region demand bar chart (Top 10 regions by avg demand)
- Outage duration chart
- Activity timeline showing recent events
- Quick action buttons

### ✅ Feature 5: Export & Download
- **CSV downloads** for energy data, outages, predictions, alerts
- **PDF report** with professional formatting (dark header, styled tables, KPI cards, recommendations)

### ✅ Feature 6: RESTful API
- Full CRUD operations via REST endpoints
- Swagger UI auto-documentation at `/docs`
- Paginated data retrieval
- API key authentication support

---

## 7. ML Algorithms Explained (For Viva)

### 7a. SARIMAX (Seasonal ARIMA with eXogenous variables)
- **What:** Time-series forecasting model that handles trend + seasonality
- **Parameters:** `order=(1,1,1)` means AR(1), differencing(1), MA(1); `seasonal_order=(1,0,1,7)` captures weekly patterns
- **Where used:** `prediction_agent.py → _forecast_region_sarimax()`
- **Why:** Energy demand has weekly cycles (weekdays vs weekends)

### 7b. GradientBoosting with Lag Features
- **What:** Ensemble ML model using past N days as input features
- **How:** Creates lag features (14-day window), trains GradientBoostingRegressor, predicts iteratively
- **Where used:** `prediction_agent.py → _forecast_region_ml()`
- **Why:** Fallback when SARIMAX isn't available; handles non-linear patterns

### 7c. Isolation Forest (Anomaly Detection)
- **What:** Unsupervised algorithm that isolates anomalies by random partitioning
- **Features used:** Current demand, relative-to-average ratio, rate-of-change
- **Where used:** `prediction_agent.py → detect_anomalies()`
- **Why:** Detects unusual consumption without labeled data
- **Contamination parameter:** Expected % of anomalies (default 10%)

### 7d. Exponential Moving Average (Simple Fallback)
- **What:** Weighted average giving more importance to recent data
- **Where used:** `prediction_agent.py → _forecast_region()`
- **Why:** Works with very small datasets (< 14 records)

---

## 8. Design Patterns Used

| Pattern | Where | Why |
|---|---|---|
| **Multi-Agent Architecture** | `agents/` directory | Each agent has a single responsibility (SRP) |
| **Repository Pattern** | `database/repository.py` | Separates data access from business logic |
| **Service Layer** | `api/services.py` | Coordinates agents and database operations |
| **Dependency Injection** | FastAPI `Depends()` | Database sessions injected into routes |
| **Configuration as Code** | `config/settings.py` | Pydantic Settings with `.env` file support |
| **Data Transfer Objects** | `models/data_models.py` | Type-safe communication between agents |

---

## 9. Demonstration Script (Step-by-Step)

### Step 1: Run the CLI pipeline
```bash
python main.py
```
*Shows:* Data ingestion → Analysis → Report generation in the terminal

### Step 2: Start the web server
```bash
python run_api.py
```

### Step 3: Open Dashboard
Navigate to: **http://localhost:8000/dashboard**

### Step 4: Show Overview Page
- Point out: Welcome banner, KPI cards, per-region chart, activity timeline, quick actions

### Step 5: Upload Data
- Click "Energy Data" → use the upload zone → upload `energy_consumption_MODIFIED.csv`

### Step 6: Run Analysis
- Click "Analysis" → click "Run Comprehensive Analysis"
- Show the results appear

### Step 7: Show Predictions
- Click "Predictions" → Generate Forecast → show the table with confidence intervals

### Step 8: Show Alerts
- Click "Alerts" → show active alerts with severity badges and doughnut chart

### Step 9: Download Report
- Click "Download PDF Report" → open the PDF and show the formatted report

### Step 10: Show API Docs
- Navigate to **http://localhost:8000/docs** → show Swagger UI with all endpoints

---

## 10. Common Viva Questions & Answers

### Q1: "What is Multi-Agent Architecture?"
**A:** A system where multiple autonomous software agents work together, each with a specific role. In our system:
- **Data Agent** handles ingestion (doesn't analyze)
- **Analysis Agent** handles computation (doesn't report)
- **Report Agent** handles NLG (doesn't access raw data)
This follows the Single Responsibility Principle and makes the system modular and maintainable.

### Q2: "Why use multiple agents instead of one script?"
**A:** Separation of concerns. Each agent can be independently tested, updated, or replaced. The Data Agent could switch from CSV to a database source without affecting the Analysis Agent. This is the same principle used in production AI systems like AutoGPT.

### Q3: "How does the Prediction Agent work?"
**A:** It uses a 3-tier forecasting approach:
1. **SARIMAX** (best) — for datasets ≥30 records with weekly seasonality
2. **GradientBoosting** (good) — for datasets ≥14 records using lag features
3. **Simple EMA** (fallback) — for very small datasets
It also does anomaly detection using Isolation Forest, which scores each point's "isolation" from normal patterns.

### Q4: "How does Isolation Forest detect anomalies?"
**A:** It randomly partitions data into trees. Normal points need many splits to isolate, anomalies need few. We use 3 features: current demand, demand relative to recent average, and rate of change. Points with low isolation scores are flagged as anomalies.

### Q5: "What is SARIMAX?"
**A:** Seasonal AutoRegressive Integrated Moving Average with eXogenous variables. We use order `(1,1,1)` — 1 AR term, 1 differencing, 1 MA term — and seasonal order `(1,0,1,7)` for weekly patterns. It's validated with train/test split and reports MAE and RMSE.

### Q6: "How does the Alert Agent determine severity?"
**A:** Based on threshold excess:
- **Critical:** >20% over threshold
- **High:** >10% over threshold
- **Medium:** >5% over threshold
- **Low:** <5% over threshold
It also deduplicates alerts to prevent flooding.

### Q7: "What database pattern do you use?"
**A:** Repository pattern with SQLAlchemy ORM. Each entity (EnergyConsumption, Outage, Prediction, Alert, AnalysisRun) has its own repository class with CRUD methods. The API layer never directly queries the database — it goes through the repository.

### Q8: "How does unstructured data parsing work?"
**A:** The Data Agent uses regex patterns to extract structured information from natural language text:
- Dates: `r'(\d{1,2}(?:st|nd|rd|th)?\s+(?:January|...))'`
- Regions: `r'(\w+)\s+region\s+experienced\s+(\w+)\s+outage'`
- Durations: `r'lasting\s+(\w+)\s+hours'`
It also converts word numbers to digits ("two" → 2).

### Q9: "What is the data normalization step?"
**A:** The `data_normalizer.py` utility auto-detects column names (handles variations like "demand_mw", "demand_MW", "energy_mwh") and converts units. This makes the system robust to different CSV formats.

### Q10: "How is the PDF report generated?"
**A:** Using ReportLab library. The PDF has:
- Dark header banner with title
- KPI summary table with colored values
- Executive summary with key statistics
- Data tables with alternating row backgrounds
- Styled alerts section with color-coded severity
- Recommendations section

### Q11: "What is FastAPI and why did you choose it?"
**A:** FastAPI is a modern Python web framework built on Starlette and Pydantic. We chose it because:
- Auto-generates Swagger/OpenAPI documentation
- Built-in request validation with Pydantic models
- Async support for high performance
- Type hints for better IDE support and fewer bugs

### Q12: "How do you handle errors?"
**A:** Multiple levels:
- Pydantic validates all request/response data
- Try/catch in each agent method with logging
- Custom exception handlers in FastAPI (`http_exception_handler`, `general_exception_handler`)
- Graceful fallbacks (e.g., SARIMAX → GradientBoosting → Simple EMA)

---

## 11. Key Commands Reference

| Command | Purpose |
|---|---|
| `python main.py` | Run CLI pipeline (ingestion → analysis → report) |
| `python run_api.py` | Start API server on port 8000 |
| Open `http://localhost:8000/dashboard` | Web dashboard |
| Open `http://localhost:8000/docs` | Swagger API documentation |
| Open `http://localhost:8000/api/v1/report/download` | Download PDF report |

---

## 12. What We Improved (Recent Changes)

| Change | Details |
|---|---|
| **Download buttons** | CSV exports for energy, outages, predictions, alerts |
| **PDF reports** | Professional formatted reports via ReportLab |
| **Overview redesign** | Welcome banner, quick actions, activity timeline |
| **Chart fix** | Per-region demand chart now shows actual varying data |
| **KPI fix** | Region count shows "across 103 regions" instead of listing all names |
| **File input hidden** | Raw `<input type="file">` hidden, clean upload zone shown |
| **New API endpoints** | `/api/v1/energy/download`, `/api/v1/report/download`, `/api/v1/energy/stats/by-region` |
