"""
Data Models for Inter-Agent Communication
==========================================
This module defines data classes used for structured communication between agents.
Each model represents a specific data entity in the energy analysis system.

Author: AI System Architect
Purpose: Academic demonstration of Agentic AI architecture
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Optional


@dataclass
class EnergyRecord:
    """
    Represents a single energy consumption record.
    Used by Data Agent to output structured consumption data.
    """
    date: datetime
    region: str
    demand_mw: float
    
    def __str__(self):
        return f"{self.date.strftime('%Y-%m-%d')} | {self.region} | {self.demand_mw} MW"


@dataclass
class OutageRecord:
    """
    Represents outage information for a specific region.
    Used by Data Agent to output structured outage data.
    """
    region: str
    outage_count: int
    total_duration_hours: float
    individual_durations: List[float] = field(default_factory=list)
    
    def __str__(self):
        return f"{self.region}: {self.outage_count} outages, {self.total_duration_hours}h total"


@dataclass
class UnstructuredReport:
    """
    Represents parsed information from unstructured text reports.
    Used by Data Agent after parsing natural language content.
    """
    raw_text: str
    extracted_data: Dict[str, any] = field(default_factory=dict)
    
    def __str__(self):
        return f"Report with {len(self.extracted_data)} extracted fields"


@dataclass
class PeakDemandAnalysis:
    """
    Results from peak demand analysis.
    Produced by Analysis Agent, consumed by Report Agent.
    """
    peak_date: datetime
    peak_region: str
    peak_demand_mw: float
    all_records: List[EnergyRecord] = field(default_factory=list)
    
    def __str__(self):
        return f"Peak: {self.peak_demand_mw} MW on {self.peak_date.strftime('%Y-%m-%d')} in {self.peak_region}"


@dataclass
class OutageAnalysis:
    """
    Results from outage pattern analysis.
    Produced by Analysis Agent, consumed by Report Agent.
    """
    regional_outages: List[OutageRecord]
    total_outages: int
    most_affected_region: str
    highest_duration_region: str
    
    def __str__(self):
        return f"Total outages: {self.total_outages}, Most affected: {self.most_affected_region}"


@dataclass
class AnalysisResults:
    """
    Complete analysis results bundle.
    Aggregates all analytical outputs for the Report Agent.
    """
    peak_demand: PeakDemandAnalysis
    outage_analysis: OutageAnalysis
    timestamp: datetime = field(default_factory=datetime.now)
    
    def __str__(self):
        return f"Analysis completed at {self.timestamp.strftime('%Y-%m-%d %H:%M:%S')}"


@dataclass
class DecisionSupportReport:
    """
    Final natural language report.
    Produced by Report Agent as the system's final output.
    """
    summary: str
    insights: List[str]
    recommendations: List[str]
    generated_at: datetime = field(default_factory=datetime.now)
    
    def __str__(self):
        return f"Report with {len(self.insights)} insights and {len(self.recommendations)} recommendations"
    
    def to_text(self) -> str:
        """Generate formatted text output for console display."""
        lines = [
            "="*80,
            "DECISION SUPPORT REPORT - ENERGY CONSUMPTION & OUTAGE ANALYSIS",
            "="*80,
            f"Generated: {self.generated_at.strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "SUMMARY",
            "-"*80,
            self.summary,
            "",
            "KEY INSIGHTS",
            "-"*80
        ]
        
        for i, insight in enumerate(self.insights, 1):
            lines.append(f"{i}. {insight}")
        
        lines.extend([
            "",
            "RECOMMENDATIONS",
            "-"*80
        ])
        
        for i, rec in enumerate(self.recommendations, 1):
            lines.append(f"{i}. {rec}")
        
        lines.extend([
            "",
            "="*80
        ])
        
        return "\n".join(lines)
