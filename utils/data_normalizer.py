"""
Data Normalizer
================
Utilities to detect, normalize and standardize incoming tabular datasets
so downstream agents can rely on a consistent schema: `date`, `region`, `demand_mw`.

Features:
- Detect common column name synonyms for date/region/demand
- Parse heterogeneous datetime formats
- Convert units (kW -> MW) when column names indicate units
- Aggregate to daily per-region values
"""
from typing import Dict, Tuple, Optional
import pandas as pd
import numpy as np


DATE_CANDIDATES = ['date', 'timestamp', 'time', 'datetime', 'day']
REGION_CANDIDATES = ['region', 'area', 'zone', 'location', 'site']
DEMAND_CANDIDATES = ['demand_mw', 'demand', 'load', 'consumption', 'energy', 'power', 'demand_kw', 'demand_kwh']


def _find_column(columns: pd.Index, candidates: list) -> Optional[str]:
    cols_lower = {c.lower(): c for c in columns}
    for cand in candidates:
        # exact match
        if cand in cols_lower:
            return cols_lower[cand]
    # fuzzy: contains
    for col_lower, col in cols_lower.items():
        for cand in candidates:
            if cand in col_lower:
                return col
    return None


def detect_and_normalize(df: pd.DataFrame) -> pd.DataFrame:
    """Detect date/region/demand columns and return normalized DataFrame.

    Returns a DataFrame with columns: `date` (datetime), `region` (str), `demand_mw` (float).
    Rows with missing essential values are dropped.
    """
    # Work on a copy
    df = df.copy()

    # Detect columns
    date_col = _find_column(df.columns, DATE_CANDIDATES)
    region_col = _find_column(df.columns, REGION_CANDIDATES)
    demand_col = _find_column(df.columns, DEMAND_CANDIDATES)

    # If no explicit date column, try to build from year/month/day
    if date_col is None:
        lower_cols = [c.lower() for c in df.columns]
        if {'year', 'month', 'day'}.issubset(set(lower_cols)):
            try:
                df['date'] = pd.to_datetime(df[[c for c in df.columns if c.lower() in ('year','month','day')]])
                date_col = 'date'
            except Exception:
                date_col = None

    # Parse dates
    if date_col is not None:
        # Avoid using `infer_datetime_format` for pandas versions that don't support it.
        df['_date_parsed'] = pd.to_datetime(df[date_col], errors='coerce')
    else:
        df['_date_parsed'] = pd.NaT

    # Region
    if region_col is not None:
        df['_region'] = df[region_col].astype(str).str.strip().str.title()
    else:
        # If region is missing, set to 'Unknown' (will be grouped later)
        df['_region'] = 'Unknown'

    # Demand
    if demand_col is not None:
        # coerce to numeric
        df['_demand_raw'] = pd.to_numeric(df[demand_col], errors='coerce')
        # Unit conversion heuristics: if column name contains 'kw', convert to MW
        if 'kw' in demand_col.lower():
            df['_demand_mw'] = df['_demand_raw'] / 1000.0
        elif 'kwh' in demand_col.lower():
            # kWh is energy; if data is daily energy, convert to average MW roughly: MW = kWh / 24
            df['_demand_mw'] = df['_demand_raw'] / 1000.0 / 24.0
        else:
            # If values are very large (e.g., > 5000), they might be kW; fall back heuristic
            median_val = float(df['_demand_raw'].median(skipna=True) or 0.0)
            if median_val > 5000:
                df['_demand_mw'] = df['_demand_raw'] / 1000.0
            else:
                df['_demand_mw'] = df['_demand_raw']
    else:
        df['_demand_raw'] = np.nan
        df['_demand_mw'] = np.nan

    # Keep only normalized columns
    out = df[['_date_parsed', '_region', '_demand_mw']].rename(columns={
        '_date_parsed': 'date',
        '_region': 'region',
        '_demand_mw': 'demand_mw'
    })

    # Drop rows without date or demand
    out = out.dropna(subset=['date', 'demand_mw'])

    # Normalize date to midnight (daily frequency)
    out['date'] = pd.to_datetime(out['date']).dt.normalize()

    # Aggregate duplicates: group by region + date and take mean
    out = out.groupby(['region', 'date'], as_index=False)['demand_mw'].mean()

    return out
