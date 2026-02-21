"""
Prediction Agent - ML-Powered Forecasting and Anomaly Detection
================================================================
Role: Predict future energy demand and detect anomalous patterns

Capabilities:
1. Time series forecasting using multiple approaches
2. Anomaly detection using statistical and ML methods
3. Confidence interval estimation
4. Model persistence and versioning

Author: AI System Architect
Purpose: Production-grade ML-powered predictions
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Tuple, Optional
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error
try:
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    HAS_SARIMAX = True
except Exception:
    HAS_SARIMAX = False
from sklearn.ensemble import GradientBoostingRegressor
import joblib
import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.data_models import EnergyRecord
from utils.logger import get_logger


class PredictionAgent:
    """
    Autonomous agent for ML-powered predictions.
    
    Agent Characteristics:
    - Autonomy: Independently trains models and generates predictions
    - Intelligence: Uses machine learning for forecasting and anomaly detection
    - Adaptability: Can be retrained with new data
    """
    
    def __init__(self, model_dir: str = "./models/trained"):
        """
        Initialize the Prediction Agent.
        
        Args:
            model_dir: Directory to save/load trained models
        """
        self.name = "Prediction Agent"
        self.role = "ML-Powered Forecasting & Anomaly Detection"
        self.model_dir = model_dir
        self.logger = get_logger(__name__, agent_name=self.name, log_format="text")
        
        # Ensure model directory exists
        os.makedirs(model_dir, exist_ok=True)
        
        # Model state
        self.anomaly_detector = None
        self.scaler = StandardScaler()
        
        self.logger.log_agent_start()
    
    def log(self, message: str):
        """Log agent activity."""
        self.logger.info(message)
    
    def forecast_demand(
        self,
        energy_records: List[EnergyRecord],
        forecast_days: int = 7,
        region: Optional[str] = None
    ) -> List[Dict]:
        """
        Forecast future energy demand using multiple methods.
        
        Uses simple statistical methods and moving averages.
        For production, consider integrating Prophet or LSTM models.
        
        Args:
            energy_records: Historical energy consumption data
            forecast_days: Number of days to forecast
            region: Specific region to forecast (None for all regions)
            
        Returns:
            List of forecast dictionaries with predictions and confidence intervals
        """
        self.logger.log_agent_action(
            "demand_forecasting",
            {"forecast_days": forecast_days, "region": region}
        )
        
        if not energy_records:
            self.log("No energy records provided for forecasting")
            return []
        
        # Convert to DataFrame
        df = self._records_to_dataframe(energy_records)
        
        # Filter by region if specified
        if region:
            df = df[df['region'] == region]
        
        if df.empty:
            self.log(f"No data available for region: {region}")
            return []
        
        # Group by region and generate forecasts
        forecasts = []
        for reg in df['region'].unique():
            region_df = df[df['region'] == reg].sort_values('date')
            # Try improved forecasting first (SARIMAX), fall back to simple EMA
            if HAS_SARIMAX and len(region_df) >= 30:
                region_forecasts = self._forecast_region_sarimax(region_df, forecast_days, reg)
            elif len(region_df) >= 14:
                region_forecasts = self._forecast_region_ml(region_df, forecast_days, reg)
            else:
                region_forecasts = self._forecast_region(region_df, forecast_days, reg)
            forecasts.extend(region_forecasts)
        
        self.logger.log_agent_result(
            "demand_forecasting",
            success=True,
            details={"forecasts_generated": len(forecasts)}
        )
        
        return forecasts

    def _forecast_region_sarimax(
        self,
        region_df: pd.DataFrame,
        forecast_days: int,
        region: str
    ) -> List[Dict]:
        """
        Forecast using SARIMAX with simple train/test validation.
        Falls back to `_forecast_region` on failure.
        """
        try:
            # Prepare series (daily frequency)
            # - ensure datetime index, sort, deduplicate duplicate timestamps by taking the mean
            # - reindex to a daily range and interpolate missing values so SARIMAX doesn't fail
            idx = pd.to_datetime(region_df['date'])
            series = pd.Series(region_df['demand_mw'].values, index=idx)
            series = series.sort_index()
            # collapse duplicate timestamps by averaging
            series = series.groupby(level=0).mean()
            # create a complete daily index between min and max date and reindex
            try:
                full_idx = pd.date_range(start=series.index.min(), end=series.index.max(), freq='D')
                series = series.reindex(full_idx)
                # time-based interpolation, then back/forward fill any remaining NAs
                # use explicit bfill/ffill to avoid pandas version differences
                series = series.interpolate(method='time').bfill().ffill()
            except Exception:
                # Keep original series as fallback
                series = series.asfreq('D').ffill().bfill()

            # Train/test split for validation (last 14 days test)
            test_size = min(14, int(len(series) * 0.2))
            if test_size < 1:
                test_size = 1
            train, test = series[:-test_size], series[-test_size:]

            # Fit SARIMAX with simple order (1,1,1)(1,0,1,7) weekly seasonality
            model = SARIMAX(train, order=(1,1,1), seasonal_order=(1,0,1,7), enforce_stationarity=False, enforce_invertibility=False)
            fitted = model.fit(disp=False)

            # Forecast for test period and compute metrics
            pred_test = fitted.forecast(steps=len(test))
            mae = float(mean_absolute_error(test.values, pred_test.values))
            rmse = float(np.sqrt(mean_squared_error(test.values, pred_test.values)))

            # Refit on full series and forecast horizon
            model_full = SARIMAX(series, order=(1,1,1), seasonal_order=(1,0,1,7), enforce_stationarity=False, enforce_invertibility=False)
            fitted_full = model_full.fit(disp=False)
            fc = fitted_full.get_forecast(steps=forecast_days)
            mean_fc = fc.predicted_mean
            ci = fc.conf_int(alpha=0.05)

            forecasts = []
            last_date = pd.to_datetime(region_df['date']).max()
            for i in range(forecast_days):
                fd = last_date + timedelta(days=(i+1))
                val = float(mean_fc.iloc[i])
                lower = float(ci.iloc[i, 0])
                upper = float(ci.iloc[i, 1])
                forecasts.append({
                    'region': region,
                    'predicted_date': fd,
                    'predicted_value': max(0.0, val),
                    'confidence_lower': max(0.0, lower),
                    'confidence_upper': upper,
                    'prediction_type': 'forecast',
                    'model_version': 'v2.0_sarimax',
                    'validation_metrics': {'mae': mae, 'rmse': rmse}
                })

            return forecasts
        except Exception as e:
            # Fallback to simpler method
            self.log(f"SARIMAX forecasting failed for region {region}: {e}")
            return self._forecast_region(region_df, forecast_days, region)

    def _forecast_region_ml(
        self,
        region_df: pd.DataFrame,
        forecast_days: int,
        region: str
    ) -> List[Dict]:
        """
        Forecast using a GradientBoostingRegressor on lag features.
        Provides train/test validation metrics.
        """
        try:
            df = region_df.sort_values('date').copy()
            df['date'] = pd.to_datetime(df['date'])
            series = df['demand_mw'].values

            # Create lag features
            max_lag = min(14, len(series) - 1)
            X, y = [], []
            for i in range(max_lag, len(series)):
                lags = series[i-max_lag:i]
                X.append(lags)
                y.append(series[i])
            X = np.array(X)
            y = np.array(y)

            if len(y) < 5:
                return self._forecast_region(region_df, forecast_days, region)

            # Train/test split
            split = max(1, int(len(y) * 0.8))
            X_train, X_test = X[:split], X[split:]
            y_train, y_test = y[:split], y[split:]

            model = GradientBoostingRegressor(n_estimators=200, random_state=42)
            model.fit(X_train, y_train)

            # Validation
            y_pred = model.predict(X_test)
            mae = float(mean_absolute_error(y_test, y_pred))
            rmse = float(np.sqrt(mean_squared_error(y_test, y_pred)))

            # Forecast iteratively
            last_window = series[-max_lag:].tolist()
            forecasts = []
            last_date = pd.to_datetime(df['date']).max()
            for day in range(1, forecast_days + 1):
                x_in = np.array(last_window[-max_lag:]).reshape(1, -1)
                pred = float(model.predict(x_in)[0])
                fd = last_date + timedelta(days=day)
                # update window
                last_window.append(pred)

                # Simple IC using training std
                conf_width = np.std(series) * 1.5

                forecasts.append({
                    'region': region,
                    'predicted_date': fd,
                    'predicted_value': max(0.0, pred),
                    'confidence_lower': max(0.0, pred - conf_width),
                    'confidence_upper': pred + conf_width,
                    'prediction_type': 'forecast',
                    'model_version': 'v2.0_gb_lags',
                    'validation_metrics': {'mae': mae, 'rmse': rmse}
                })

            return forecasts
        except Exception as e:
            self.log(f"ML forecasting failed for region {region}: {e}")
            return self._forecast_region(region_df, forecast_days, region)
    
    def _forecast_region(
        self,
        region_df: pd.DataFrame,
        forecast_days: int,
        region: str
    ) -> List[Dict]:
        """
        Forecast demand for a specific region.
        
        Uses exponential moving average with seasonal components.
        
        Args:
            region_df: DataFrame with region's historical data
            forecast_days: Number of days to forecast
            region: Region name
            
        Returns:
            List of forecast dictionaries
        """
        # Extract demand values
        demands = region_df['demand_mw'].values
        dates = pd.to_datetime(region_df['date'])
        
        # Calculate statistics
        mean_demand = np.mean(demands)
        std_demand = np.std(demands)
        
        # Calculate trend (simple linear)
        if len(demands) > 1:
            x = np.arange(len(demands))
            trend = np.polyfit(x, demands, 1)[0]
        else:
            trend = 0
        
        # Generate forecasts
        forecasts = []
        last_date = dates.max()
        
        for day in range(1, forecast_days + 1):
            # Forecast date
            forecast_date = last_date + timedelta(days=day)
            
            # Simple forecast: recent average + trend
            recent_window = min(7, len(demands))
            recent_avg = np.mean(demands[-recent_window:])
            forecast_value = recent_avg + (trend * day)
            
            # Add some seasonality (weekly pattern)
            day_of_week = forecast_date.dayofweek
            if day_of_week >= 5:  # Weekend
                forecast_value *= 0.85  # Lower demand on weekends
            
            # Confidence intervals (wider for longer forecasts)
            confidence_width = std_demand * (1 + 0.2 * day)
            
            forecasts.append({
                'region': region,
                'predicted_date': forecast_date,
                'predicted_value': max(0, forecast_value),
                'confidence_lower': max(0, forecast_value - confidence_width),
                'confidence_upper': forecast_value + confidence_width,
                'prediction_type': 'forecast',
                'model_version': 'v1.0_simple_ema'
            })
        
        return forecasts
    
    def detect_anomalies(
        self,
        energy_records: List[EnergyRecord],
        contamination: float = 0.1
    ) -> List[Dict]:
        """
        Detect anomalous energy consumption patterns using Isolation Forest.
        
        Args:
            energy_records: Historical energy consumption data
            contamination: Expected proportion of anomalies (0.1 = 10%)
            
        Returns:
            List of anomaly dictionaries with scores and flags
        """
        self.logger.log_agent_action(
            "anomaly_detection",
            {"record_count": len(energy_records), "contamination": contamination}
        )
        
        if not energy_records or len(energy_records) < 10:
            self.log("Insufficient data for anomaly detection (need at least 10 records)")
            return []
        
        # Convert to DataFrame
        df = self._records_to_dataframe(energy_records)
        
        # Prepare features
        features = self._prepare_anomaly_features(df)
        
        # Train Isolation Forest
        iso_forest = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=100
        )
        
        # Fit and predict
        anomaly_labels = iso_forest.fit_predict(features)
        anomaly_scores = iso_forest.score_samples(features)
        
        # Identify anomalies
        anomalies = []
        anomaly_count = 0
        
        for idx, (label, score) in enumerate(zip(anomaly_labels, anomaly_scores)):
            if label == -1:  # Anomaly detected
                anomaly_count += 1
                record = energy_records[idx]
                
                # Calculate severity based on score
                severity = self._calculate_anomaly_severity(score, anomaly_scores)
                
                anomalies.append({
                    'date': record.date,
                    'region': record.region,
                    'demand_mw': record.demand_mw,
                    'is_anomaly': True,
                    'anomaly_score': float(score),
                    'severity': severity,
                    'prediction_type': 'anomaly'
                })
        
        self.logger.log_agent_result(
            "anomaly_detection",
            success=True,
            details={"anomalies_found": anomaly_count, "total_records": len(energy_records)}
        )
        
        return anomalies
    
    def _prepare_anomaly_features(self, df: pd.DataFrame) -> np.ndarray:
        """
        Prepare features for anomaly detection.
        
        Args:
            df: DataFrame with energy data
            
        Returns:
            Feature matrix for anomaly detection
        """
        features = []
        
        for region in df['region'].unique():
            region_df = df[df['region'] == region].sort_values('date')
            demands = region_df['demand_mw'].values
            
            for i, demand in enumerate(demands):
                # Feature 1: Current demand
                feat = [demand]
                
                # Feature 2: Relative to recent average
                if i >= 3:
                    recent_avg = np.mean(demands[max(0, i-7):i])
                    feat.append(demand / (recent_avg + 1e-6))
                else:
                    feat.append(1.0)
                
                # Feature 3: Rate of change
                if i > 0:
                    rate_of_change = (demand - demands[i-1]) / (demands[i-1] + 1e-6)
                    feat.append(rate_of_change)
                else:
                    feat.append(0.0)
                
                features.append(feat)
        
        return np.array(features)
    
    def _calculate_anomaly_severity(
        self,
        score: float,
        all_scores: np.ndarray
    ) -> str:
        """
        Calculate anomaly severity based on score distribution.
        
        Args:
            score: Anomaly score for specific point
            all_scores: All anomaly scores
            
        Returns:
            Severity level: 'low', 'medium', 'high', 'critical'
        """
        # Calculate percentiles
        p25 = np.percentile(all_scores, 25)
        p10 = np.percentile(all_scores, 10)
        p5 = np.percentile(all_scores, 5)
        
        if score < p5:
            return 'critical'
        elif score < p10:
            return 'high'
        elif score < p25:
            return 'medium'
        else:
            return 'low'
    
    def _records_to_dataframe(self, records: List[EnergyRecord]) -> pd.DataFrame:
        """
        Convert energy records to pandas DataFrame.
        
        Args:
            records: List of EnergyRecord objects
            
        Returns:
            DataFrame with energy data
        """
        data = []
        for record in records:
            data.append({
                'date': record.date,
                'region': record.region,
                'demand_mw': record.demand_mw
            })
        
        return pd.DataFrame(data)
    
    def save_model(self, model_name: str, model_object):
        """
        Save trained model to disk.
        
        Args:
            model_name: Name for the model file
            model_object: Trained model object
        """
        filepath = os.path.join(self.model_dir, f"{model_name}.pkl")
        joblib.dump(model_object, filepath)
        self.log(f"Model saved: {filepath}")
    
    def load_model(self, model_name: str):
        """
        Load trained model from disk.
        
        Args:
            model_name: Name of the model file
            
        Returns:
            Loaded model object or None if not found
        """
        filepath = os.path.join(self.model_dir, f"{model_name}.pkl")
        if os.path.exists(filepath):
            model = joblib.load(filepath)
            self.log(f"Model loaded: {filepath}")
            return model
        else:
            self.log(f"Model not found: {filepath}")
            return None


# Agent demonstration
if __name__ == "__main__":
    print("="*80)
    print("PREDICTION AGENT - ML-Powered Forecasting & Anomaly Detection")
    print("="*80)
    
    agent = PredictionAgent()
    agent.log("Agent initialized and ready for predictions")
    agent.log(f"Role: {agent.role}")
    print()
