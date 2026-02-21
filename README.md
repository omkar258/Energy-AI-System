# AI-Driven Decision Support System for Energy Consumption & Outage Analysis

## 🎯 Project Overview

A **multi-agent AI system** that analyzes energy consumption and outage data to provide intelligent decision support in natural language. This project demonstrates the principles of **Agentic AI Architecture** where specialized autonomous agents collaborate to achieve complex goals.

### System Objective
Build an intelligent system that:
- Ingests structured (CSV/JSON) and unstructured (text) data
- Performs intelligent analysis using specialized agents
- Generates human-readable decision support insights in natural language

## 🏗️ Architecture

### Agent-Based Design

```
┌─────────────────────────────────────────────────────────────┐
│                   Multi-Agent Controller                     │
│                  (Orchestrates Workflow)                     │
└────────────────────────┬────────────────────────────────────┘
                         │
         ┌───────────────┼───────────────┐
         ▼               ▼               ▼
    ┌────────┐     ┌──────────┐    ┌──────────┐
    │  Data  │────▶│ Analysis │───▶│  Report  │
    │ Agent  │     │  Agent   │    │  Agent   │
    └────────┘     └──────────┘    └──────────┘
         │              │               │
    CSV/JSON      Peak Demand      Natural
    Parsing       Analysis          Language
    Text NLP      Outage Stats     Generation
```

### Agent Responsibilities

#### 1️ **Data Agent** (`agents/data_agent.py`)
- **Role:** Data ingestion and preprocessing
- **Capabilities:**
  - Load structured CSV data (energy consumption)
  - Load structured JSON data (outage logs)
  - Parse unstructured text reports using regex patterns
  - Clean and normalize data formats
  - Output standardized data objects

#### 2️ **Analysis Agent** (`agents/analysis_agent.py`)
- **Role:** Intelligent data analysis and pattern detection
- **Capabilities:**
  - Identify peak energy demand (date, region, value)
  - Analyze outage frequency across regions
  - Calculate outage duration and severity
  - Generate comparative regional statistics
  - Detect anomalous consumption patterns

#### 3️⃣ **Report Agent** (`agents/report_agent.py`)
- **Role:** Natural language report generation
- **Capabilities:**
  - Convert analytical results to narrative text
  - Generate executive summaries
  - Produce actionable insights for non-technical users
  - Create data-driven recommendations
  - Format decision support reports

## 📁 Project Structure

```
Energy-AI-System/
│
├── agents/                          # Agent modules
│   ├── data_agent.py               # Data ingestion & processing
│   ├── analysis_agent.py           # Data analysis & pattern detection
│   └── report_agent.py             # Natural language generation
│
├── models/                          # Data models
│   └── data_models.py              # Dataclasses for inter-agent communication
│
├── data/                            # Sample datasets
│   ├── energy_consumption.csv      # Structured energy data
│   ├── outage_logs.json            # Structured outage data
│   └── unstructured_report.txt     # Unstructured text report
│
├── main.py                          # Main controller script
├── requirements.txt                 # Python dependencies
└── README.md                        # This file
```

## 🚀 Setup & Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Navigate to the project directory:**
   ```bash
   cd Energy-AI-System
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation:**
   ```bash
   python --version
   pip list
   ```

##  Running the System

### Execute the multi-agent system:

```bash
python main.py
```

### Expected Output

The system will execute in **4 phases**:

1. **PHASE 1: DATA INGESTION & PROCESSING**
   - Data Agent loads CSV, JSON, and text files
   - Parses and normalizes all data sources

2. **PHASE 2: INTELLIGENT ANALYSIS**
   - Analysis Agent identifies peak demand
   - Calculates outage statistics
   - Generates analytical insights

3. **PHASE 3: REPORT GENERATION**
   - Report Agent converts data to natural language
   - Creates executive summary
   - Formulates recommendations

4. **PHASE 4: DECISION SUPPORT OUTPUT**
   - Displays formatted report with:
     - Executive summary
     - Key insights
     - Actionable recommendations

## 📊 Sample Data

### Energy Consumption Data (`energy_consumption.csv`)
- **Format:** CSV with columns: date, region, demand_mw
- **Content:** 24 records across 4 regions over 6 days
- **Peak:** 650.5 MW on 2023-12-31 in North region

### Outage Logs (`outage_logs.json`)
- **Format:** JSON with region, count, duration, individual durations
- **Content:** 3 regional outage records
- **Key Finding:** South region had 5-hour extended outage

### Unstructured Report (`unstructured_report.txt`)
- **Format:** Natural language text report
- **Content:** Detailed narrative of outages by region
- **Demonstrates:** NLP-like parsing capability

## 🧪 Testing Individual Agents

Each agent can be tested independently:

```bash
# Test Data Agent
python agents/data_agent.py

# Test Analysis Agent
python agents/analysis_agent.py

# Test Report Agent
python agents/report_agent.py
```

##  Academic Demonstration

### Agentic AI Principles Demonstrated

1. **Autonomy:** Each agent operates independently with clear responsibilities
2. **Role Separation:** Distinct agents for data, analysis, and reporting
3. **Communication:** Agents communicate via structured data objects
4. **Modularity:** Easy to add new agents or modify existing ones
5. **Transparency:** Logging shows agent actions for understanding

### Key Concepts for Viva

- **Inter-Agent Communication:** Uses dataclasses (models/data_models.py) for structured message passing
- **Data Flow:** Unidirectional from Data → Analysis → Report
- **NLP Simulation:** Regex-based parsing demonstrates natural language understanding
- **Rule-Based NLG:** Template-based natural language generation for reports
- **Scalability:** Architecture supports adding more agents (e.g., Prediction Agent, Alert Agent)

## 📝 Expected Output Example

```
================================================================================
DECISION SUPPORT REPORT - ENERGY CONSUMPTION & OUTAGE ANALYSIS
================================================================================
Generated: 2024-01-15 10:30:45

SUMMARY
--------------------------------------------------------------------------------
Energy analysis reveals peak consumption of 650.50 MW on December 31, 2023 
in the North region. System stability was impacted by 4 outages across 3 
regions, with the South region experiencing the most significant service 
disruption. Immediate infrastructure improvements are recommended for 
critical regions.

KEY INSIGHTS
--------------------------------------------------------------------------------
1. The peak energy demand was recorded on 31 December 2023 in the North 
   region, reaching 650.50 MW...

2. A total of 4 outages were recorded across 3 regions...

3. The North region experienced 2 outages with a total downtime of 2.0 hours...

4. The South region experienced one outage with a total downtime of 5.0 hours...

RECOMMENDATIONS
--------------------------------------------------------------------------------
1. Monitor and enhance grid capacity in the North region to handle peak 
   demands exceeding 650 MW...

2. Improve grid resilience in the South region due to extended outage 
   duration (5.0 hours total)...

3. Implement real-time monitoring systems across all regions...

================================================================================
```

## 🔧 Customization

### Adding New Data
- Replace CSV/JSON files in the `data/` directory
- Ensure column names match: `date`, `region`, `demand_mw`
- JSON structure: `{"outages": [{"region": ..., "outage_count": ..., ...}]}`

### Extending Functionality
- Add new agents in `agents/` directory
- Define new data models in `models/data_models.py`
- Update `main.py` controller to integrate new agents

## 📚 Dependencies

- **pandas:** Data manipulation and CSV processing
- **numpy:** Numerical operations (installed with pandas)
- **Standard library:** json, re, datetime, typing, dataclasses

## 🤝 Contributing

This is an academic demonstration project. For educational purposes:
1. Fork the repository
2. Experiment with different agent configurations
3. Add new analytical capabilities
4. Enhance NLP parsing patterns

## 📄 License

This project is for educational and demonstration purposes.

## 👨‍💻 Author

AI System Architect  
**Purpose:** Academic demonstration of Agentic AI architecture  
**Project:** Multi-Agent Decision Support System

---

**Note:** This system demonstrates Agentic AI principles suitable for academic evaluation and viva presentations. The modular design with clear agent responsibilities makes it easy to explain the architecture and data flow.
