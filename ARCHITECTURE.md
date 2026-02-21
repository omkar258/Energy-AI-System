# System Architecture Documentation

## 🏗️ Multi-Agent AI System Architecture

### High-Level Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                        MULTI-AGENT CONTROLLER                        │
│                         (main.py)                                    │
│  - Initializes all agents                                           │
│  - Orchestrates workflow                                            │
│  - Manages data flow between agents                                 │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                             │ Coordinates
                             ▼
        ┌────────────────────────────────────────────────┐
        │        AGENT EXECUTION PIPELINE                 │
        └────────────────────────────────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        ▼                    ▼                    ▼
┌──────────────┐     ┌──────────────┐    ┌──────────────┐
│  DATA AGENT  │────▶│ANALYSIS AGENT│───▶│ REPORT AGENT │
│              │     │              │    │              │
│ - CSV Load   │     │ - Peak Demand│    │ - NL Summary │
│ - JSON Load  │     │ - Outage Stat│    │ - Insights   │
│ - Text Parse │     │ - Regional   │    │ - Recommend. │
└──────────────┘     └──────────────┘    └──────────────┘
        │                    │                    │
        ▼                    ▼                    ▼
    [Structured          [Analysis          [Decision
     Data Objects]        Results]           Support Report]
```

## 📊 Data Flow Diagram

```
INPUT SOURCES                    AGENTS                      OUTPUT
─────────────                   ────────                    ──────

┌──────────────┐
│energy_consump│
│tion.csv      │──┐
└──────────────┘  │
                  │
┌──────────────┐  │            ┌────────────┐
│outage_logs   │  ├───────────▶│            │
│  .json       │──┤            │   DATA     │
└──────────────┘  │            │   AGENT    │
                  │            │            │
┌──────────────┐  │            └──────┬─────┘
│unstructured_ │  │                   │
│report.txt    │──┘                   │
└──────────────┘                      │
                                      ▼
                              ┌───────────────┐
                              │ EnergyRecord  │
                              │ OutageRecord  │
                              │Unstructured   │
                              │   Report      │
                              └───────┬───────┘
                                      │
                                      ▼
                              ┌────────────┐
                              │            │
                              │  ANALYSIS  │
                              │   AGENT    │
                              │            │
                              └──────┬─────┘
                                      │
                                      ▼
                              ┌───────────────┐
                              │PeakDemand     │
                              │ Analysis      │
                              │OutageAnalysis │
                              └───────┬───────┘
                                      │
                                      ▼
                              ┌────────────┐
                              │            │
                              │   REPORT   │
                              │   AGENT    │
                              │            │
                              └──────┬─────┘
                                      │
                                      ▼
                              ┌───────────────┐
                              │  Decision     │───────▶ CONSOLE
                              │  Support      │         OUTPUT
                              │  Report       │
                              └───────────────┘
```

## 🔄 Agent Communication Protocol

### Data Models (models/data_models.py)

```python
# Data Agent Output Models
EnergyRecord       → Contains: date, region, demand_mw
OutageRecord       → Contains: region, count, duration
UnstructuredReport → Contains: raw_text, extracted_data

# Analysis Agent Output Models
PeakDemandAnalysis → Contains: peak_date, peak_region, peak_demand_mw
OutageAnalysis     → Contains: regional_outages, total_outages, most_affected
AnalysisResults    → Bundles: PeakDemandAnalysis + OutageAnalysis

# Report Agent Output Model
DecisionSupportReport → Contains: summary, insights, recommendations
```

## 🔧 Component Breakdown

### 1. Data Agent (agents/data_agent.py)

**Class:** `DataAgent`

**Methods:**
- `load_energy_consumption_csv(filepath)` → List[EnergyRecord]
- `load_outage_logs_json(filepath)` → List[OutageRecord]
- `parse_unstructured_report(filepath)` → UnstructuredReport

**Technologies:**
- pandas for CSV processing
- json for JSON parsing
- regex for text pattern extraction

**Agent Characteristics:**
- **Autonomy:** Independently handles all data ingestion
- **Responsibility:** Data cleaning, normalization, standardization
- **Output:** Structured data objects for downstream consumption

---

### 2. Analysis Agent (agents/analysis_agent.py)

**Class:** `AnalysisAgent`

**Methods:**
- `analyze_peak_demand(energy_records)` → PeakDemandAnalysis
- `analyze_outages(outage_records)` → OutageAnalysis
- `perform_comprehensive_analysis(energy, outage)` → AnalysisResults
- `calculate_regional_statistics(energy_records)` → Dict
- `detect_anomalies(energy_records)` → List[EnergyRecord]

**Analytical Capabilities:**
- Peak demand identification
- Regional comparison
- Outage frequency analysis
- Severity assessment (duration-based)
- Statistical aggregation

**Agent Characteristics:**
- **Autonomy:** Self-contained analytical logic
- **Responsibility:** Pattern detection, statistical computation
- **Input:** Structured data from Data Agent
- **Output:** Analytical results for Report Agent

---

### 3. Report Agent (agents/report_agent.py)

**Class:** `ReportAgent`

**Methods:**
- `generate_peak_demand_narrative(peak_analysis)` → str
- `generate_outage_insights(outage_analysis)` → List[str]
- `generate_recommendations(peak, outage)` → List[str]
- `create_executive_summary(peak, outage)` → str
- `generate_report(analysis_results)` → DecisionSupportReport
- `display_report(report)` → void (console output)

**NLG Capabilities:**
- Template-based text generation
- Context-aware narrative construction
- Rule-based recommendation engine
- Executive summary generation

**Agent Characteristics:**
- **Autonomy:** Independent natural language generation
- **Responsibility:** Convert data to human-readable insights
- **Input:** Analytical results from Analysis Agent
- **Output:** Natural language decision support report

---

## 🎯 Design Principles

### 1. Separation of Concerns
Each agent has a single, well-defined responsibility:
- Data Agent: Data processing only
- Analysis Agent: Analytics only
- Report Agent: Narrative generation only

### 2. Loose Coupling
Agents communicate through standardized data models, not direct dependencies.

### 3. High Cohesion
All methods within an agent are related to its core responsibility.

### 4. Scalability
New agents can be added without modifying existing ones:
- Prediction Agent (forecast future demand)
- Alert Agent (real-time monitoring)
- Visualization Agent (generate charts)

### 5. Transparency
Each agent logs its activities for debugging and understanding.

## 📦 File Organization

```
Energy-AI-System/
│
├── agents/                    # Autonomous agent modules
│   ├── data_agent.py         # 277 lines - Data ingestion
│   ├── analysis_agent.py     # 266 lines - Analytics
│   └── report_agent.py       # 298 lines - NLG
│
├── models/                    # Shared data structures
│   └── data_models.py        # 149 lines - Dataclasses
│
├── data/                      # Sample datasets
│   ├── energy_consumption.csv    # 25 lines - Energy data
│   ├── outage_logs.json          # 22 lines - Outage data
│   └── unstructured_report.txt   # 25 lines - Text report
│
├── main.py                    # 202 lines - Controller
├── requirements.txt           # 13 lines - Dependencies
├── README.md                  # 271 lines - Documentation
├── QUICKSTART.md              # 106 lines - Quick guide
└── ARCHITECTURE.md            # This file
```

## 🔍 Execution Flow

### Step-by-Step Process

1. **Initialization (main.py)**
   ```
   Controller creates instances of all three agents
   ```

2. **Phase 1: Data Ingestion**
   ```
   Data Agent → Load CSV → Parse JSON → Extract text patterns
   Output: Structured data objects (24 energy records, 3 outage records)
   ```

3. **Phase 2: Analysis**
   ```
   Analysis Agent → Identify peak demand → Analyze outages → Compare regions
   Output: AnalysisResults with peak and outage analysis
   ```

4. **Phase 3: Report Generation**
   ```
   Report Agent → Generate narratives → Create insights → Formulate recommendations
   Output: DecisionSupportReport with natural language content
   ```

5. **Phase 4: Display**
   ```
   Report Agent → Format report → Display to console
   Output: Human-readable decision support report
   ```

## 🧩 Extension Points

### Adding New Agents

```python
# Example: Prediction Agent

class PredictionAgent:
    def __init__(self):
        self.name = "Prediction Agent"
        self.role = "Demand Forecasting"
    
    def forecast_demand(self, energy_records):
        # Implement forecasting logic
        return ForecastResults(...)
```

### Adding New Data Sources

```python
# In Data Agent
def load_weather_data(self, filepath):
    # Load weather data that might correlate with demand
    return List[WeatherRecord]
```

### Adding New Analysis Methods

```python
# In Analysis Agent
def correlate_weather_demand(self, energy_records, weather_records):
    # Analyze correlation between weather and energy demand
    return CorrelationAnalysis(...)
```

## 📚 Key Technologies

- **Python 3.8+**: Core language
- **pandas**: Data manipulation (CSV processing)
- **numpy**: Numerical operations
- **dataclasses**: Structured data models
- **regex (re)**: Text pattern matching
- **datetime**: Temporal analysis
- **typing**: Type hints for clarity

## 🎓 Academic Relevance

This architecture demonstrates:

1. **Agentic AI Principles**: Autonomous, goal-oriented agents
2. **Modular Design**: Clean separation of concerns
3. **Data Pipeline**: ETL-like processing (Extract, Transform, Load)
4. **NLP Simulation**: Pattern-based text understanding
5. **NLG**: Rule-based natural language generation
6. **Decision Support**: From raw data to actionable insights

Perfect for academic demonstrations, viva presentations, and educational purposes.

---

**Version:** 1.0  
**Last Updated:** February 2024  
**Purpose:** Academic demonstration of multi-agent AI systems
