"""
Analysis Agent - Autonomous Data Analysis & Pattern Detection Agent
====================================================================
Role: Perform intelligent analysis on processed data

Responsibilities:
1. Identify peak energy demand periods
2. Detect peak demand date and region
3. Analyze outage frequency, duration, and affected regions
4. Generate statistical insights and patterns

Author: AI System Architect
Purpose: Academic demonstration of Agentic AI architecture
"""

from datetime import datetime
from typing import List, Dict, Tuple, Optional
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.data_models import (
    EnergyRecord, OutageRecord, PeakDemandAnalysis, 
    OutageAnalysis, AnalysisResults
)


class AnalysisAgent:
    """
    Autonomous agent responsible for data analysis and pattern detection.
    
    Agent Characteristics:
    - Autonomy: Independently performs analytical computations
    - Role Clarity: Focused on analysis, not data loading or reporting
    - Communication: Receives data from Data Agent, outputs to Report Agent
    """
    
    def __init__(self):
        """Initialize the Analysis Agent."""
        self.name = "Analysis Agent"
        self.role = "Data Analysis & Pattern Detection"
        
    def log(self, message: str):
        """Log agent activity for transparency."""
        print(f"[{self.name}] {message}")
    
    def analyze_peak_demand(self, energy_records: List[EnergyRecord]) -> PeakDemandAnalysis:
        """
        Identify peak energy demand from consumption records.
        
        Analysis logic:
        1. Find the record with maximum demand_mw
        2. Extract date, region, and demand value
        3. Return structured analysis result
        
        Args:
            energy_records: List of EnergyRecord objects from Data Agent
            
        Returns:
            PeakDemandAnalysis object with peak information
        """
        self.log(f"Analyzing peak demand from {len(energy_records)} records")
        
        if not energy_records:
            self.log("WARNING: No energy records to analyze")
            return PeakDemandAnalysis(
                peak_date=datetime.now(),
                peak_region="Unknown",
                peak_demand_mw=0.0,
                all_records=[]
            )
        
        # Find record with maximum demand
        peak_record = max(energy_records, key=lambda r: r.demand_mw)
        
        self.log(f"Peak demand identified: {peak_record.demand_mw} MW on "
                f"{peak_record.date.strftime('%Y-%m-%d')} in {peak_record.region}")
        
        # Create analysis result
        analysis = PeakDemandAnalysis(
            peak_date=peak_record.date,
            peak_region=peak_record.region,
            peak_demand_mw=peak_record.demand_mw,
            all_records=energy_records
        )
        
        return analysis
    
    def analyze_outages(self, outage_records: List[OutageRecord]) -> OutageAnalysis:
        """
        Analyze outage patterns across regions.
        
        Analysis logic:
        1. Calculate total outages across all regions
        2. Identify region with most outages (frequency)
        3. Identify region with longest total duration (severity)
        4. Generate comparative insights
        
        Args:
            outage_records: List of OutageRecord objects from Data Agent
            
        Returns:
            OutageAnalysis object with outage statistics
        """
        self.log(f"Analyzing outage patterns from {len(outage_records)} regional records")
        
        if not outage_records:
            self.log("WARNING: No outage records to analyze")
            return OutageAnalysis(
                regional_outages=[],
                total_outages=0,
                most_affected_region="None",
                highest_duration_region="None"
            )
        
        # Calculate total outages
        total_outages = sum(record.outage_count for record in outage_records)
        self.log(f"Total outages across all regions: {total_outages}")
        
        # Find region with most outages (frequency)
        most_affected = max(outage_records, key=lambda r: r.outage_count)
        self.log(f"Most affected region by frequency: {most_affected.region} "
                f"({most_affected.outage_count} outages)")
        
        # Find region with longest total duration (severity)
        highest_duration = max(outage_records, key=lambda r: r.total_duration_hours)
        self.log(f"Most affected region by duration: {highest_duration.region} "
                f"({highest_duration.total_duration_hours} hours total)")
        
        # Create analysis result
        analysis = OutageAnalysis(
            regional_outages=outage_records,
            total_outages=total_outages,
            most_affected_region=most_affected.region,
            highest_duration_region=highest_duration.region
        )
        
        return analysis
    
    def perform_comprehensive_analysis(
        self, 
        energy_records: List[EnergyRecord],
        outage_records: List[OutageRecord]
    ) -> AnalysisResults:
        """
        Perform complete analysis of all available data.
        
        This is the main entry point for the Analysis Agent, coordinating
        multiple analytical functions and producing a comprehensive result.
        
        Args:
            energy_records: Energy consumption data from Data Agent
            outage_records: Outage data from Data Agent
            
        Returns:
            AnalysisResults object containing all analytical insights
        """
        self.log("Starting comprehensive analysis")
        self.log("-" * 50)
        
        # Perform peak demand analysis
        peak_analysis = self.analyze_peak_demand(energy_records)
        
        # Perform outage analysis
        outage_analysis = self.analyze_outages(outage_records)
        
        # Bundle results
        results = AnalysisResults(
            peak_demand=peak_analysis,
            outage_analysis=outage_analysis
        )
        
        self.log("-" * 50)
        self.log("Comprehensive analysis completed successfully")
        
        return results
    
    def calculate_regional_statistics(
        self, 
        energy_records: List[EnergyRecord]
    ) -> Dict[str, Dict[str, float]]:
        """
        Calculate statistical metrics per region.
        
        Additional analytical capability for detailed regional insights.
        
        Args:
            energy_records: List of energy consumption records
            
        Returns:
            Dictionary with regional statistics (avg, max, min demand)
        """
        self.log("Calculating regional statistics")
        
        regional_data = {}
        
        # Group records by region
        for record in energy_records:
            if record.region not in regional_data:
                regional_data[record.region] = []
            regional_data[record.region].append(record.demand_mw)
        
        # Calculate statistics
        statistics = {}
        for region, demands in regional_data.items():
            statistics[region] = {
                'average_demand': sum(demands) / len(demands),
                'max_demand': max(demands),
                'min_demand': min(demands),
                'record_count': len(demands)
            }
            
            self.log(f"{region}: Avg={statistics[region]['average_demand']:.2f} MW, "
                    f"Max={statistics[region]['max_demand']:.2f} MW")
        
        return statistics
    
    def detect_anomalies(
        self, 
        energy_records: List[EnergyRecord],
        threshold_multiplier: float = 1.5
    ) -> List[EnergyRecord]:
        """
        Detect anomalous consumption patterns.
        
        Uses a simple threshold-based approach: records exceeding 
        threshold_multiplier * average are flagged as anomalies.
        
        Args:
            energy_records: List of energy consumption records
            threshold_multiplier: Multiplier for average to detect anomalies
            
        Returns:
            List of records identified as anomalies
        """
        if not energy_records:
            return []
        
        # Calculate overall average demand
        avg_demand = sum(r.demand_mw for r in energy_records) / len(energy_records)
        threshold = avg_demand * threshold_multiplier
        
        # Identify anomalies
        anomalies = [r for r in energy_records if r.demand_mw > threshold]
        
        if anomalies:
            self.log(f"Detected {len(anomalies)} anomalous records "
                    f"(threshold: {threshold:.2f} MW)")
        else:
            self.log("No anomalies detected")
        
        return anomalies


# Agent demonstration
if __name__ == "__main__":
    print("="*60)
    print("ANALYSIS AGENT - Standalone Test")
    print("="*60)
    
    agent = AnalysisAgent()
    agent.log("Agent initialized and ready")
    agent.log(f"Role: {agent.role}")
    print()
