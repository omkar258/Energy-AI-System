# Installation Guide - Energy AI System v2.0

## Quick Start (Recommended)

### Option 1: Minimal Installation (Phase 1 Only)

Install only the dependencies needed for Phase 1 features:

```powershell
pip install -r requirements-minimal.txt
```

**This includes:**
- ✅ Data processing (pandas, numpy)
- ✅ Machine learning (scikit-learn, joblib)
- ✅ Database (SQLAlchemy)
- ✅ Configuration (pydantic, python-dotenv)
- ✅ Logging (python-json-logger)

---

### Option 2: Full Installation (All Phases)

Install all dependencies including future features:

```powershell
pip install -r requirements.txt
```

**Note:** Some packages (Prophet, FastAPI) may have installation issues on Windows. Use Option 1 if you encounter problems.

---

## Step-by-Step Installation

### 1. Verify Python Version

```powershell
python --version
```

**Required:** Python 3.8 or higher

---

### 2. Create Virtual Environment (Recommended)

```powershell
# Create virtual environment
python -m venv venv

# Activate on Windows PowerShell
.\venv\Scripts\Activate.ps1

# Activate on Windows Command Prompt
.\venv\Scripts\activate.bat
```

---

### 3. Install Dependencies

```powershell
# Minimal (recommended for testing)
pip install -r requirements-minimal.txt

# Or full installation
pip install -r requirements.txt
```

---

### 4. Run Setup Script

```powershell
python setup.py
```

This will:
- Create necessary directories
- Initialize the database
- Create .env file from template
- Verify all dependencies

---

### 5. Test Installation

```powershell
# Test with demo
python demo_v2.py

# Or run original system
python main.py
```

---

## Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'pythonjsonlogger'"

**Solution:**
```powershell
pip install python-json-logger
```

The package name is `python-json-logger` (with hyphens), not `pythonjsonlogger`.

---

### Issue: "ModuleNotFoundError: No module named 'pydantic_settings'"

**Solution:**
```powershell
pip install pydantic-settings
```

Requires pydantic v2.x and pydantic-settings separately.

---

### Issue: Prophet Installation Fails

**Solution:**
Prophet is optional and not required for Phase 1. Use minimal requirements:
```powershell
pip install -r requirements-minimal.txt
```

If you need Prophet later, install it separately:
```powershell
pip install prophet
```

On Windows, you may need to install dependencies first:
```powershell
pip install pystan
pip install prophet
```

---

### Issue: "Cannot find 'data' directory"

**Solution:**
Run the setup script:
```powershell
python setup.py
```

Or create manually:
```powershell
mkdir data, logs, models\trained
```

---

### Issue: "Database initialization failed"

**Solution:**
Ensure you have write permissions in the project directory:
```powershell
# Check if data directory exists
Test-Path .\data

# Create if missing
mkdir data -Force

# Run setup again
python setup.py
```

---

### Issue: SQLAlchemy version conflicts

**Solution:**
```powershell
# Uninstall old versions
pip uninstall sqlalchemy -y

# Install specific version
pip install "sqlalchemy>=2.0.0"
```

---

### Issue: Pydantic v1 vs v2 conflicts

**Solution:**
```powershell
# Uninstall all pydantic packages
pip uninstall pydantic pydantic-settings -y

# Reinstall with correct versions
pip install "pydantic>=2.5.0" "pydantic-settings>=2.1.0"
```

---

## Dependency Details

### Core Dependencies (Required)

| Package | Version | Purpose |
|---------|---------|---------|
| pandas | ≥1.5.0 | Data manipulation |
| numpy | ≥1.23.0 | Numerical operations |
| scikit-learn | ≥1.3.0 | Machine learning |
| joblib | ≥1.3.0 | Model persistence |
| sqlalchemy | ≥2.0.0 | Database ORM |
| pydantic | ≥2.5.0 | Data validation |
| pydantic-settings | ≥2.1.0 | Settings management |
| python-json-logger | ≥2.0.7 | Structured logging |
| python-dotenv | ≥1.0.0 | Environment variables |

---

### Optional Dependencies (Phase 2-4)

| Package | Version | Purpose | Status |
|---------|---------|---------|--------|
| fastapi | ≥0.104.0 | REST API | Phase 2 |
| uvicorn | ≥0.24.0 | ASGI server | Phase 2 |
| pytest | ≥7.4.0 | Testing | Phase 2 |
| prophet | ≥1.1.4 | Advanced forecasting | Optional |
| alembic | ≥1.12.0 | DB migrations | Optional |

---

## Verification Commands

### Check Installed Packages

```powershell
pip list | Select-String "pandas|numpy|scikit|pydantic|sqlalchemy|joblib|json-logger|dotenv"
```

### Expected Output:
```
numpy                1.23.0+
pandas               1.5.0+
python-dotenv        1.0.0+
python-json-logger   2.0.7+
scikit-learn         1.3.0+
joblib               1.3.0+
pydantic             2.5.0+
pydantic-settings    2.1.0+
SQLAlchemy           2.0.0+
```

---

### Test Individual Components

```powershell
# Test database
python -c "from database.connection import init_database; init_database(); print('✓ Database OK')"

# Test configuration
python -c "from config.settings import get_settings; print('✓ Config OK')"

# Test logging
python -c "from utils.logger import get_logger; logger = get_logger(__name__); print('✓ Logging OK')"

# Test prediction agent
python agents/prediction_agent.py

# Test alert agent
python agents/alert_agent.py
```

---

## Offline Installation

If you don't have internet access:

### 1. Download packages on a connected machine:
```powershell
pip download -r requirements-minimal.txt -d packages
```

### 2. Transfer the `packages` folder to offline machine

### 3. Install from local packages:
```powershell
pip install --no-index --find-links=packages -r requirements-minimal.txt
```

---

## Development Installation

For development with editable installs:

```powershell
# Install in development mode
pip install -e .

# Install dev dependencies
pip install -r requirements-minimal.txt
pip install pytest black flake8 mypy
```

---

## Uninstallation

To completely remove the system:

```powershell
# Uninstall packages
pip uninstall -r requirements-minimal.txt -y

# Remove virtual environment (if used)
deactivate
Remove-Item -Recurse -Force venv

# Remove generated files (optional)
Remove-Item -Recurse -Force data/energy_system.db, logs/*.log, models/trained/*.pkl
```

---

## Platform-Specific Notes

### Windows
- Use PowerShell or Command Prompt
- Activate venv: `.\venv\Scripts\Activate.ps1`
- Path separator: `\`

### Linux/Mac
- Use bash or zsh
- Activate venv: `source venv/bin/activate`
- Path separator: `/`

---

## Getting Help

If you encounter issues:

1. Check this guide's Troubleshooting section
2. Review IMPROVEMENTS.md for feature documentation
3. Ensure Python version ≥ 3.8
4. Try minimal installation first: `pip install -r requirements-minimal.txt`
5. Run setup script: `python setup.py`

---

## Success Indicators

✅ Installation successful if:
- `pip list` shows all required packages
- `python setup.py` completes without errors
- `python demo_v2.py` runs successfully
- `python main.py` produces output

---

**Ready to go!** 🎉

Now run:
```powershell
python demo_v2.py
```

to see all the new v2.0 features in action!
