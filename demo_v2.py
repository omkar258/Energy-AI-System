"""
Energy AI System v2.0 - Comprehensive Feature Demo
==================================================
Demonstrates all new capabilities of the upgraded system.

Author: AI System Architect
Purpose: Showcase production-grade features
"""

import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.data_agent import DataAgent
from agents.analysis_agent import AnalysisAgent
from agents.report_agent import ReportAgent
from agents.prediction_agent import PredictionAgent
from agents.alert_agent import AlertAgent

from database.connection import init_database, get_db_context
from database.repository import (
    EnergyRepository, OutageRepository, 
    PredictionRepository, AlertRepository
)


def print_section(title):
    """Print section header."""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80 + "\n")


def demo_traditional_workflow():
    """Demonstrate original v1.0 workflow."""
    print_section("PART 1: Traditional Workflow (v1.0 Features)")
    
    # Define data paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    
    energy_csv = os.path.join(data_dir, "energy_consumption.csv")
    outage_json = os.path.join(data_dir, "outage_logs.json")
    unstructured_txt = os.path.join(data_dir, "unstructured_report.txt")
    
    # Initialize original agents
    data_agent = DataAgent()
    analysis_agent = AnalysisAgent()
    report_agent = ReportAgent()
    
    print("📊 Loading data...")
    energy_records = data_agent.load_energy_consumption_csv(energy_csv)
    outage_records = data_agent.load_outage_logs_json(outage_json)
    unstructured = data_agent.parse_unstructured_report(unstructured_txt)
    
    print(f"  ✓ Loaded {len(energy_records)} energy records")
    print(f"  ✓ Loaded {len(outage_records)} outage records")
    
    print("\n🔍 Analyzing data...")
    analysis_results = analysis_agent.perform_comprehensive_analysis(
        energy_records, outage_records
    )
    
    print("\n📝 Generating report...")
    report = report_agent.generate_report(analysis_results)
    
    print("\n" + "─"*80)
    report_agent.display_report(report)
    print("─"*80)
    
    return energy_records, outage_records


def demo_ml_predictions(energy_records):
    """Demonstrate ML-powered predictions."""
    print_section("PART 2: ML-Powered Predictions (NEW in v2.0)")
    
    prediction_agent = PredictionAgent()
    
    # Forecasting
    print("🔮 Generating 7-day demand forecast...")
    forecasts = prediction_agent.forecast_demand(
        energy_records,
        forecast_days=7
    )
    
    print(f"\n✓ Generated {len(forecasts)} forecasts")
    print("\nSample forecasts:")
    for i, forecast in enumerate(forecasts[:5]):
        date = forecast['predicted_date'].strftime('%Y-%m-%d')
        value = forecast['predicted_value']
        lower = forecast['confidence_lower']
        upper = forecast['confidence_upper']
        region = forecast['region']
        
        print(f"  {i+1}. {date} | {region}: "
              f"{value:.2f} MW (CI: {lower:.2f} - {upper:.2f})")
    
    if len(forecasts) > 5:
        print(f"  ... and {len(forecasts) - 5} more forecasts")
    
    # Anomaly Detection
    print("\n🚨 Detecting anomalies...")
    anomalies = prediction_agent.detect_anomalies(
        energy_records,
        contamination=0.1
    )
    
    print(f"\n✓ Detected {len(anomalies)} anomalies")
    
    if anomalies:
        print("\nAnomaly summary:")
        critical = [a for a in anomalies if a['severity'] == 'critical']
        high = [a for a in anomalies if a['severity'] == 'high']
        medium = [a for a in anomalies if a['severity'] == 'medium']
        low = [a for a in anomalies if a['severity'] == 'low']
        
        print(f"  🔴 Critical: {len(critical)}")
        print(f"  🟠 High:     {len(high)}")
        print(f"  🟡 Medium:   {len(medium)}")
        print(f"  🟢 Low:      {len(low)}")
        
        if critical or high:
            print("\nTop anomalies:")
            for anomaly in (critical + high)[:3]:
                date = anomaly['date'].strftime('%Y-%m-%d')
                region = anomaly['region']
                demand = anomaly['demand_mw']
                severity = anomaly['severity']
                print(f"  ⚠️  [{severity.upper()}] {region} on {date}: {demand:.2f} MW")
    else:
        print("  ℹ️  No significant anomalies detected")
    
    return forecasts, anomalies


def demo_intelligent_alerting(energy_records, outage_records, anomalies):
    """Demonstrate intelligent alerting system."""
    print_section("PART 3: Intelligent Alerting (NEW in v2.0)")
    
    alert_agent = AlertAgent()
    
    print("🔔 Monitoring system and generating alerts...")
    print(f"  Thresholds:")
    print(f"    - Peak demand: {alert_agent.peak_demand_threshold} MW")
    print(f"    - Outage duration: {alert_agent.outage_duration_threshold} hours")
    
    alerts = alert_agent.monitor_and_alert(
        energy_records,
        outage_records,
        anomalies
    )
    
    print(f"\n✓ Generated {len(alerts)} alerts")
    
    if alerts:
        # Group by severity
        severity_counts = {}
        for alert in alerts:
            severity_counts[alert.severity] = severity_counts.get(alert.severity, 0) + 1
        
        print("\nAlert summary by severity:")
        for severity in ['critical', 'high', 'medium', 'low']:
            count = severity_counts.get(severity, 0)
            if count > 0:
                emoji = {'critical': '🔴', 'high': '🟠', 'medium': '🟡', 'low': '🟢'}
                print(f"  {emoji[severity]} {severity.capitalize()}: {count}")
        
        print("\nAlert details:")
        for i, alert in enumerate(alerts[:5], 1):
            print(f"\n  Alert #{i}:")
            print(f"    Type: {alert.alert_type}")
            print(f"    Severity: {alert.severity.upper()}")
            print(f"    Region: {alert.region or 'System-wide'}")
            print(f"    Title: {alert.title}")
            print(f"    Message: {alert.message[:120]}...")
        
        if len(alerts) > 5:
            print(f"\n  ... and {len(alerts) - 5} more alerts")
    else:
        print("\n  ✅ No alerts - system operating normally")
    
    return alerts


def demo_database_persistence(energy_records, outage_records, forecasts, alerts):
    """Demonstrate database persistence."""
    print_section("PART 4: Database Persistence (NEW in v2.0)")
    
    print("💾 Initializing database...")
    init_database()
    print("  ✓ Database initialized")
    
    with get_db_context() as db:
        print("\n📥 Saving data to database...")
        
        # Save energy records (sample)
        sample_energy = [
            {
                'date': record.date,
                'region': record.region,
                'demand_mw': record.demand_mw
            }
            for record in energy_records[:10]
        ]
        
        energy_count = EnergyRepository.bulk_create_energy_records(db, sample_energy)
        print(f"  ✓ Saved {energy_count} energy records")
        
        # Save outage records
        outage_count = 0
        for record in outage_records:
            OutageRepository.create_outage(
                db,
                region=record.region,
                outage_count=record.outage_count,
                total_duration_hours=record.total_duration_hours,
                individual_durations=record.individual_durations
            )
            outage_count += 1
        print(f"  ✓ Saved {outage_count} outage records")
        
        # Save predictions (sample)
        prediction_count = 0
        for forecast in forecasts[:5]:
            PredictionRepository.create_prediction(
                db,
                prediction_type='forecast',
                region=forecast['region'],
                predicted_date=forecast['predicted_date'],
                predicted_value=forecast['predicted_value'],
                confidence_lower=forecast['confidence_lower'],
                confidence_upper=forecast['confidence_upper'],
                model_version=forecast['model_version']
            )
            prediction_count += 1
        print(f"  ✓ Saved {prediction_count} predictions")
        
        # Save alerts
        alert_count = 0
        for alert in alerts:
            AlertRepository.create_alert(
                db,
                alert_type=alert.alert_type,
                severity=alert.severity,
                title=alert.title,
                message=alert.message,
                region=alert.region,
                threshold_value=alert.threshold_value,
                actual_value=alert.actual_value,
                metadata=alert.metadata
            )
            alert_count += 1
        print(f"  ✓ Saved {alert_count} alerts")
        
        print("\n📊 Querying database...")
        
        # Query peak demand
        peak = EnergyRepository.get_peak_demand(db)
        if peak:
            print(f"  Peak demand: {peak.demand_mw} MW in {peak.region} on {peak.date.strftime('%Y-%m-%d')}")
        
        # Query active alerts
        active_alerts = AlertRepository.get_active_alerts(db)
        print(f"  Active alerts: {len(active_alerts)}")
        
        print("\n  ✓ Database operations completed successfully")


def print_final_summary():
    """Print final summary of demo."""
    print_section("DEMO COMPLETE - Version 2.0 Features Demonstrated")
    
    print("✅ Successfully demonstrated:")
    print()
    print("  1️⃣  Traditional Analysis (v1.0)")
    print("     - Data ingestion from CSV/JSON")
    print("     - Peak demand detection")
    print("     - Outage analysis")
    print("     - Natural language reports")
    print()
    print("  2️⃣  ML-Powered Predictions (NEW)")
    print("     - 7-day demand forecasting")
    print("     - Confidence intervals")
    print("     - Anomaly detection with Isolation Forest")
    print("     - Severity classification")
    print()
    print("  3️⃣  Intelligent Alerting (NEW)")
    print("     - Real-time monitoring")
    print("     - Threshold-based alerts")
    print("     - Dynamic severity calculation")
    print("     - Alert deduplication")
    print()
    print("  4️⃣  Database Persistence (NEW)")
    print("     - SQLAlchemy ORM")
    print("     - Repository pattern")
    print("     - CRUD operations")
    print("     - Query capabilities")
    print()
    print("🎉 The Energy AI System v2.0 is now 10x more capable!")
    print()
    print("Next steps:")
    print("  - Review IMPROVEMENTS.md for detailed documentation")
    print("  - Explore individual agent files for implementation details")
    print("  - Run setup.py to initialize your own instance")
    print("  - Integrate FastAPI for REST API access (coming in Phase 2)")
    print()
    print("="*80)


def main():
    """Main demo function."""
    print("\n" + "="*80)
    print("  ENERGY AI SYSTEM v2.0 - COMPREHENSIVE FEATURE DEMO")
    print("="*80)
    print("\nThis demo showcases all the new production-grade features added in v2.0")
    print()
    input("Press Enter to start the demo...")
    
    try:
        # Part 1: Traditional workflow
        energy_records, outage_records = demo_traditional_workflow()
        
        # Part 2: ML predictions
        forecasts, anomalies = demo_ml_predictions(energy_records)
        
        # Part 3: Intelligent alerting
        alerts = demo_intelligent_alerting(energy_records, outage_records, anomalies)
        
        # Part 4: Database persistence
        demo_database_persistence(energy_records, outage_records, forecasts, alerts)
        
        # Final summary
        print_final_summary()
        
    except Exception as e:
        print(f"\n❌ Demo error: {e}")
        import traceback
        traceback.print_exc()
        print("\nPlease ensure all dependencies are installed: pip install -r requirements.txt")


if __name__ == "__main__":
    main()
