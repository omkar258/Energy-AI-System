"""
Alert Agent - Real-Time Monitoring and Alert Generation
========================================================
Role: Monitor system metrics and generate alerts for critical events

Capabilities:
1. Threshold-based monitoring
2. Alert generation with severity levels
3. Alert deduplication and correlation
4. Multi-channel notification support

Author: AI System Architect
Purpose: Production-grade alerting and monitoring
"""

from datetime import datetime, timedelta
from typing import List, Dict, Optional, Set
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.data_models import EnergyRecord, OutageRecord
from utils.logger import get_logger
from config.settings import get_settings

settings = get_settings()


class Alert:
    """Alert data class."""
    
    def __init__(
        self,
        alert_type: str,
        severity: str,
        title: str,
        message: str,
        region: Optional[str] = None,
        threshold_value: Optional[float] = None,
        actual_value: Optional[float] = None,
        metadata: Optional[Dict] = None
    ):
        self.alert_type = alert_type
        self.severity = severity
        self.title = title
        self.message = message
        self.region = region
        self.threshold_value = threshold_value
        self.actual_value = actual_value
        self.metadata = metadata or {}
        self.timestamp = datetime.utcnow()
        self.alert_id = f"{alert_type}_{region}_{int(self.timestamp.timestamp())}"
    
    def to_dict(self) -> Dict:
        """Convert alert to dictionary."""
        return {
            'alert_id': self.alert_id,
            'alert_type': self.alert_type,
            'severity': self.severity,
            'title': self.title,
            'message': self.message,
            'region': self.region,
            'threshold_value': self.threshold_value,
            'actual_value': self.actual_value,
            'metadata': self.metadata,
            'timestamp': self.timestamp.isoformat()
        }
    
    def __str__(self):
        return f"[{self.severity.upper()}] {self.title} - {self.message}"


class AlertAgent:
    """
    Autonomous agent for monitoring and alert generation.
    
    Agent Characteristics:
    - Autonomy: Independently monitors metrics and generates alerts
    - Proactive: Detects issues before they become critical
    - Intelligent: Performs alert correlation and deduplication
    """
    
    def __init__(self):
        """Initialize the Alert Agent."""
        self.name = "Alert Agent"
        self.role = "Real-Time Monitoring & Alert Generation"
        self.logger = get_logger(__name__, agent_name=self.name, log_format="text")
        
        # Alert thresholds from configuration
        self.peak_demand_threshold = settings.peak_demand_threshold_mw
        self.outage_duration_threshold = settings.outage_duration_threshold_hours
        
        # Alert tracking for deduplication
        self.recent_alerts: Set[str] = set()
        self.alert_cooldown_minutes = 60  # Don't repeat same alert within this time
        
        self.logger.log_agent_start()
    
    def log(self, message: str):
        """Log agent activity."""
        self.logger.info(message)
    
    def monitor_and_alert(
        self,
        energy_records: List[EnergyRecord],
        outage_records: List[OutageRecord],
        anomalies: Optional[List[Dict]] = None
    ) -> List[Alert]:
        """
        Monitor all metrics and generate alerts.
        
        Args:
            energy_records: Energy consumption data
            outage_records: Outage data
            anomalies: Detected anomalies (optional)
            
        Returns:
            List of generated alerts
        """
        self.logger.log_agent_action(
            "comprehensive_monitoring",
            {
                "energy_records": len(energy_records),
                "outage_records": len(outage_records),
                "anomalies": len(anomalies) if anomalies else 0
            }
        )
        
        alerts = []
        
        # Check peak demand thresholds
        peak_alerts = self._check_peak_demand(energy_records)
        alerts.extend(peak_alerts)
        
        # Check outage severity
        outage_alerts = self._check_outage_severity(outage_records)
        alerts.extend(outage_alerts)
        
        # Check anomalies
        if anomalies:
            anomaly_alerts = self._check_anomalies(anomalies)
            alerts.extend(anomaly_alerts)
        
        # Check regional imbalance
        balance_alerts = self._check_regional_balance(energy_records)
        alerts.extend(balance_alerts)
        
        # Deduplicate alerts
        unique_alerts = self._deduplicate_alerts(alerts)
        
        self.logger.log_agent_result(
            "comprehensive_monitoring",
            success=True,
            details={
                "alerts_generated": len(unique_alerts),
                "alerts_before_dedup": len(alerts)
            }
        )
        
        # Log each alert
        for alert in unique_alerts:
            # Prefix keys to avoid logging reserved field conflicts
            alert_data = {f"alert_{k}": v for k, v in alert.to_dict().items()}
            self.logger.warning(f"Alert generated: {alert}", extra=alert_data)
        
        return unique_alerts
    
    def _check_peak_demand(self, energy_records: List[EnergyRecord]) -> List[Alert]:
        """
        Check for peak demand threshold violations.
        
        Args:
            energy_records: Energy consumption data
            
        Returns:
            List of peak demand alerts
        """
        alerts = []
        
        for record in energy_records:
            if record.demand_mw > self.peak_demand_threshold:
                # Calculate severity based on how much threshold is exceeded
                excess_percentage = ((record.demand_mw - self.peak_demand_threshold) / 
                                   self.peak_demand_threshold * 100)
                
                if excess_percentage > 20:
                    severity = 'critical'
                elif excess_percentage > 10:
                    severity = 'high'
                elif excess_percentage > 5:
                    severity = 'medium'
                else:
                    severity = 'low'
                
                alert = Alert(
                    alert_type='peak_demand',
                    severity=severity,
                    title=f'Peak Demand Alert - {record.region}',
                    message=f'Energy demand in {record.region} has exceeded threshold. '
                            f'Current: {record.demand_mw:.2f} MW, '
                            f'Threshold: {self.peak_demand_threshold:.2f} MW '
                            f'({excess_percentage:.1f}% over limit)',
                    region=record.region,
                    threshold_value=self.peak_demand_threshold,
                    actual_value=record.demand_mw,
                    metadata={
                        'date': record.date.isoformat(),
                        'excess_percentage': excess_percentage
                    }
                )
                alerts.append(alert)
        
        return alerts
    
    def _check_outage_severity(self, outage_records: List[OutageRecord]) -> List[Alert]:
        """
        Check for severe outages.
        
        Args:
            outage_records: Outage data
            
        Returns:
            List of outage alerts
        """
        alerts = []
        
        for record in outage_records:
            # Alert on long-duration outages
            if record.total_duration_hours > self.outage_duration_threshold:
                # Calculate severity
                if record.total_duration_hours > self.outage_duration_threshold * 2:
                    severity = 'critical'
                elif record.total_duration_hours > self.outage_duration_threshold * 1.5:
                    severity = 'high'
                else:
                    severity = 'medium'
                
                alert = Alert(
                    alert_type='outage_duration',
                    severity=severity,
                    title=f'Extended Outage - {record.region}',
                    message=f'The {record.region} region experienced an extended outage. '
                            f'Duration: {record.total_duration_hours:.1f} hours, '
                            f'Threshold: {self.outage_duration_threshold:.1f} hours. '
                            f'Immediate attention required.',
                    region=record.region,
                    threshold_value=self.outage_duration_threshold,
                    actual_value=record.total_duration_hours,
                    metadata={
                        'outage_count': record.outage_count,
                        'individual_durations': record.individual_durations
                    }
                )
                alerts.append(alert)
            
            # Alert on frequent outages
            if record.outage_count >= 3:
                alert = Alert(
                    alert_type='outage_frequency',
                    severity='high',
                    title=f'Frequent Outages - {record.region}',
                    message=f'The {record.region} region has experienced {record.outage_count} '
                            f'outages. This indicates potential infrastructure issues.',
                    region=record.region,
                    threshold_value=3,
                    actual_value=record.outage_count,
                    metadata={
                        'total_duration_hours': record.total_duration_hours,
                        'individual_durations': record.individual_durations
                    }
                )
                alerts.append(alert)
        
        return alerts
    
    def _check_anomalies(self, anomalies: List[Dict]) -> List[Alert]:
        """
        Generate alerts for detected anomalies.
        
        Args:
            anomalies: List of anomaly dictionaries
            
        Returns:
            List of anomaly alerts
        """
        alerts = []
        
        for anomaly in anomalies:
            # Only alert on high and critical severity anomalies
            if anomaly.get('severity') in ['high', 'critical']:
                alert = Alert(
                    alert_type='anomaly',
                    severity=anomaly['severity'],
                    title=f'Anomalous Consumption Pattern - {anomaly["region"]}',
                    message=f'Anomalous energy consumption detected in {anomaly["region"]}. '
                            f'Demand: {anomaly["demand_mw"]:.2f} MW on '
                            f'{anomaly["date"].strftime("%Y-%m-%d")}. '
                            f'This pattern deviates significantly from historical trends.',
                    region=anomaly['region'],
                    actual_value=anomaly['demand_mw'],
                    metadata={
                        'anomaly_score': anomaly['anomaly_score'],
                        'date': anomaly['date'].isoformat() if hasattr(anomaly['date'], 'isoformat') else str(anomaly['date'])
                    }
                )
                alerts.append(alert)
        
        return alerts
    
    def _check_regional_balance(self, energy_records: List[EnergyRecord]) -> List[Alert]:
        """
        Check for regional load imbalance.
        
        Args:
            energy_records: Energy consumption data
            
        Returns:
            List of load imbalance alerts
        """
        alerts = []
        
        # Calculate average demand per region
        regional_demands = {}
        for record in energy_records:
            if record.region not in regional_demands:
                regional_demands[record.region] = []
            regional_demands[record.region].append(record.demand_mw)
        
        # Calculate averages
        regional_avg = {
            region: sum(demands) / len(demands)
            for region, demands in regional_demands.items()
        }
        
        if len(regional_avg) > 1:
            # Find max and min
            max_region = max(regional_avg.items(), key=lambda x: x[1])
            min_region = min(regional_avg.items(), key=lambda x: x[1])
            
            # Calculate imbalance ratio
            imbalance_ratio = max_region[1] / (min_region[1] + 1e-6)
            
            # Alert if significant imbalance (>2x difference)
            if imbalance_ratio > 2.0:
                alert = Alert(
                    alert_type='load_imbalance',
                    severity='medium',
                    title='Regional Load Imbalance Detected',
                    message=f'Significant load imbalance detected. '
                            f'{max_region[0]} region avg: {max_region[1]:.2f} MW, '
                            f'{min_region[0]} region avg: {min_region[1]:.2f} MW. '
                            f'Ratio: {imbalance_ratio:.2f}x. Consider load redistribution.',
                    metadata={
                        'max_region': max_region[0],
                        'min_region': min_region[0],
                        'imbalance_ratio': imbalance_ratio,
                        'regional_averages': regional_avg
                    }
                )
                alerts.append(alert)
        
        return alerts
    
    def _deduplicate_alerts(self, alerts: List[Alert]) -> List[Alert]:
        """
        Remove duplicate alerts based on cooldown period.
        
        Args:
            alerts: List of generated alerts
            
        Returns:
            Deduplicated list of alerts
        """
        unique_alerts = []
        
        for alert in alerts:
            # Create unique key based on alert type and region
            alert_key = f"{alert.alert_type}_{alert.region}"
            
            # Check if we've seen this alert recently
            if alert_key not in self.recent_alerts:
                unique_alerts.append(alert)
                self.recent_alerts.add(alert_key)
            else:
                self.log(f"Suppressed duplicate alert: {alert_key}")
        
        # Clean up old entries (simple approach - in production use time-based expiry)
        if len(self.recent_alerts) > 100:
            self.recent_alerts.clear()
        
        return unique_alerts
    
    def send_notifications(self, alerts: List[Alert]):
        """
        Send notifications for alerts.
        
        In production, this would integrate with email, SMS, Slack, etc.
        For now, it logs the notifications.
        
        Args:
            alerts: List of alerts to notify
        """
        if not settings.alert_enabled:
            self.log("Alerts are disabled in configuration")
            return
        
        for alert in alerts:
            self.log(f"NOTIFICATION: {alert}")
            
            # In production, add integrations here:
            # - Email via SMTP
            # - Slack webhook
            # - SMS via Twilio
            # - PagerDuty for critical alerts
            
            if alert.severity == 'critical':
                self.log(f"⚠️  CRITICAL ALERT - Immediate action required: {alert.title}")


# Agent demonstration
if __name__ == "__main__":
    print("="*80)
    print("ALERT AGENT - Real-Time Monitoring & Alert Generation")
    print("="*80)
    
    agent = AlertAgent()
    agent.log("Agent initialized and ready for monitoring")
    agent.log(f"Role: {agent.role}")
    agent.log(f"Peak demand threshold: {agent.peak_demand_threshold} MW")
    agent.log(f"Outage duration threshold: {agent.outage_duration_threshold} hours")
    print()
