# 🚀 Quick Start Guide

## Installation & Running

### 1. Install Dependencies
```bash
pip install pandas numpy
```

### 2. Run the System
```bash
python main.py
```

That's it! The system will automatically:
- Load all sample data from the `data/` folder
- Process through all three agents
- Generate and display a decision support report

## System Output Overview

### 4 Execution Phases:
1. **DATA INGESTION** - Data Agent loads CSV, JSON, and text files
2. **ANALYSIS** - Analysis Agent identifies patterns and statistics
3. **REPORT GENERATION** - Report Agent creates natural language output
4. **DECISION SUPPORT** - Final formatted report displayed

## Testing Individual Agents

```bash
# Test each agent separately
python agents/data_agent.py
python agents/analysis_agent.py
python agents/report_agent.py
```

## File Locations

- **Main Script:** `main.py`
- **Agents:** `agents/` folder
- **Data Models:** `models/data_models.py`
- **Sample Data:** `data/` folder

## For Viva Preparation

### Key Points to Explain:

1. **Agent Architecture:**
   - Data Agent → Analysis Agent → Report Agent
   - Each agent has clear, separate responsibilities

2. **Inter-Agent Communication:**
   - Uses Python dataclasses (see `models/data_models.py`)
   - Structured data objects passed between agents

3. **Data Processing:**
   - **Structured:** CSV (pandas), JSON (json library)
   - **Unstructured:** Text parsing with regex patterns

4. **Analysis Capabilities:**
   - Peak demand detection
   - Outage frequency and duration analysis
   - Regional comparisons

5. **Natural Language Generation:**
   - Rule-based NLG
   - Executive summaries
   - Actionable recommendations

## Expected Results

- **Peak Demand:** 650.5 MW on December 31, 2023 (North region)
- **Total Outages:** 4 across 3 regions
- **Critical Finding:** South region had 5-hour extended outage
- **Recommendations:** 4 actionable infrastructure improvements

## Modifying Sample Data

Edit files in `data/` folder:
- `energy_consumption.csv` - Add more dates/regions/demands
- `outage_logs.json` - Modify outage statistics
- `unstructured_report.txt` - Change narrative report content

System will automatically process any changes!

## Troubleshooting

**Problem:** Module not found error  
**Solution:** Run `pip install pandas numpy`

**Problem:** File not found error  
**Solution:** Ensure you're in the `Energy-AI-System` directory

**Problem:** Import errors  
**Solution:** Make sure all files are in correct folders as shown in README.md

## System Requirements

- Python 3.8+
- pandas library
- numpy library
- 10 MB disk space

---

**Ready for demonstration!** 🎓
