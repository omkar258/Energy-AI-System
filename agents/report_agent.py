"""
Report Agent - Autonomous Natural Language Report Generation Agent
===================================================================
Role: Convert analytical results into human-readable decision support reports

Responsibilities:
1. Transform analytical data into natural language explanations
2. Generate actionable insights for non-technical users
3. Produce recommendations based on analysis patterns
4. Format reports for decision-making support

Author: AI System Architect
Purpose: Academic demonstration of Agentic AI architecture
"""

from typing import List
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.data_models import (
    AnalysisResults, DecisionSupportReport, 
    PeakDemandAnalysis, OutageAnalysis, OutageRecord
)


class ReportAgent:
    """
    Autonomous agent responsible for natural language report generation.
    
    Agent Characteristics:
    - Autonomy: Independently generates narrative reports from structured data
    - Role Clarity: Focused on NLG and communication, not analysis
    - Communication: Receives from Analysis Agent, outputs human-readable reports
    """
    
    def __init__(self):
        """Initialize the Report Agent."""
        self.name = "Report Agent"
        self.role = "Natural Language Report Generation"
        
    def log(self, message: str):
        """Log agent activity for transparency."""
        print(f"[{self.name}] {message}")
    
    def generate_peak_demand_narrative(self, peak_analysis: PeakDemandAnalysis) -> str:
        """
        Generate natural language description of peak demand.
        
        Converts structured peak demand data into readable text.
        
        Args:
            peak_analysis: Peak demand analysis from Analysis Agent
            
        Returns:
            Natural language narrative string
        """
        date_str = peak_analysis.peak_date.strftime('%d %B %Y')
        
        narrative = (
            f"The peak energy demand was recorded on {date_str} "
            f"in the {peak_analysis.peak_region} region, "
            f"reaching {peak_analysis.peak_demand_mw:.2f} MW. "
            f"This represents the highest consumption level across all monitored periods."
        )
        
        return narrative
    
    def generate_outage_insights(self, outage_analysis: OutageAnalysis) -> List[str]:
        """
        Generate insights about outage patterns.
        
        Creates multiple insight statements about outage characteristics.
        
        Args:
            outage_analysis: Outage analysis from Analysis Agent
            
        Returns:
            List of insight strings
        """
        insights = []
        
        # Total outage insight
        insights.append(
            f"A total of {outage_analysis.total_outages} outages were recorded "
            f"across {len(outage_analysis.regional_outages)} regions."
        )
        
        # Regional outage details
        for outage in outage_analysis.regional_outages:
            if outage.outage_count == 1:
                outage_text = "one outage"
            else:
                outage_text = f"{outage.outage_count} outages"
            
            insights.append(
                f"The {outage.region} region experienced {outage_text} "
                f"with a total downtime of {outage.total_duration_hours:.1f} hours."
            )
        
        # Comparative analysis
        if len(outage_analysis.regional_outages) > 1:
            # Find severity comparison
            duration_severity = {}
            for outage in outage_analysis.regional_outages:
                avg_duration = outage.total_duration_hours / max(outage.outage_count, 1)
                duration_severity[outage.region] = avg_duration
            
            most_severe = max(duration_severity.items(), key=lambda x: x[1])
            
            if duration_severity[most_severe[0]] > 3:
                insights.append(
                    f"The {most_severe[0]} region shows higher outage severity "
                    f"with an average of {most_severe[1]:.1f} hours per incident."
                )
        
        return insights
    
    def generate_recommendations(
        self, 
        peak_analysis: PeakDemandAnalysis,
        outage_analysis: OutageAnalysis
    ) -> List[str]:
        """
        Generate actionable recommendations based on analysis.
        
        Uses rule-based logic to produce decision support recommendations.
        
        Args:
            peak_analysis: Peak demand analysis
            outage_analysis: Outage analysis
            
        Returns:
            List of recommendation strings
        """
        recommendations = []
        
        # Recommendation 1: Peak demand region capacity
        recommendations.append(
            f"Monitor and enhance grid capacity in the {peak_analysis.peak_region} region "
            f"to handle peak demands exceeding {peak_analysis.peak_demand_mw:.0f} MW."
        )
        
        # Recommendation 2: Outage severity analysis
        if outage_analysis.regional_outages:
            # Find region with longest single outage
            longest_duration_region = None
            longest_duration = 0
            
            for outage in outage_analysis.regional_outages:
                if outage.total_duration_hours > longest_duration:
                    longest_duration = outage.total_duration_hours
                    longest_duration_region = outage.region
            
            # Critical recommendation if duration > 4 hours
            if longest_duration > 4:
                recommendations.append(
                    f"Improve grid resilience in the {longest_duration_region} region "
                    f"due to extended outage duration ({longest_duration:.1f} hours total). "
                    f"Consider backup systems and faster response protocols."
                )
            elif longest_duration > 0:
                recommendations.append(
                    f"Enhance maintenance protocols in the {longest_duration_region} region "
                    f"to reduce outage duration and improve service reliability."
                )
        
        # Recommendation 3: Frequency-based action
        if outage_analysis.total_outages > 2:
            most_frequent = outage_analysis.most_affected_region
            recommendations.append(
                f"Conduct infrastructure assessment in the {most_frequent} region "
                f"to identify root causes of frequent outages and implement preventive measures."
            )
        
        # Recommendation 4: Correlation between peak and outages
        if peak_analysis.peak_region == outage_analysis.highest_duration_region:
            recommendations.append(
                f"The {peak_analysis.peak_region} region experiences both peak demand "
                f"and significant outages. Prioritize infrastructure upgrades in this region "
                f"to prevent cascading failures during high-demand periods."
            )
        
        # General recommendation
        recommendations.append(
            "Implement real-time monitoring systems across all regions to enable "
            "proactive response to demand spikes and potential outage events."
        )
        
        return recommendations
    
    def create_executive_summary(
        self,
        peak_analysis: PeakDemandAnalysis,
        outage_analysis: OutageAnalysis
    ) -> str:
        """
        Create a concise executive summary.
        
        Args:
            peak_analysis: Peak demand analysis
            outage_analysis: Outage analysis
            
        Returns:
            Executive summary string
        """
        date_str = peak_analysis.peak_date.strftime('%B %d, %Y')
        
        summary = (
            f"Energy analysis reveals peak consumption of {peak_analysis.peak_demand_mw:.2f} MW "
            f"on {date_str} in the {peak_analysis.peak_region} region. "
            f"System stability was impacted by {outage_analysis.total_outages} outages "
            f"across {len(outage_analysis.regional_outages)} regions, "
            f"with the {outage_analysis.highest_duration_region} region experiencing "
            f"the most significant service disruption. "
            f"Immediate infrastructure improvements are recommended for critical regions."
        )
        
        return summary
    
    def generate_report(self, analysis_results: AnalysisResults) -> DecisionSupportReport:
        """
        Generate complete decision support report.
        
        This is the main entry point for the Report Agent, coordinating
        all narrative generation functions.
        
        Args:
            analysis_results: Complete analysis from Analysis Agent
            
        Returns:
            DecisionSupportReport with natural language content
        """
        self.log("Generating decision support report")
        self.log("-" * 50)
        
        # Generate summary
        self.log("Creating executive summary")
        summary = self.create_executive_summary(
            analysis_results.peak_demand,
            analysis_results.outage_analysis
        )
        
        # Generate insights
        self.log("Generating key insights")
        insights = []
        
        # Peak demand narrative
        peak_narrative = self.generate_peak_demand_narrative(analysis_results.peak_demand)
        insights.append(peak_narrative)
        
        # Outage insights
        outage_insights = self.generate_outage_insights(analysis_results.outage_analysis)
        insights.extend(outage_insights)
        
        # Generate recommendations
        self.log("Formulating recommendations")
        recommendations = self.generate_recommendations(
            analysis_results.peak_demand,
            analysis_results.outage_analysis
        )
        
        # Create report object
        report = DecisionSupportReport(
            summary=summary,
            insights=insights,
            recommendations=recommendations
        )
        
        self.log("-" * 50)
        self.log(f"Report generation completed: {len(insights)} insights, "
                f"{len(recommendations)} recommendations")
        
        return report
    
    def display_report(self, report: DecisionSupportReport):
        """
        Display the report to console.
        
        Args:
            report: DecisionSupportReport to display
        """
        print("\n")
        print(report.to_text())


# Agent demonstration
if __name__ == "__main__":
    print("="*60)
    print("REPORT AGENT - Standalone Test")
    print("="*60)
    
    agent = ReportAgent()
    agent.log("Agent initialized and ready")
    agent.log(f"Role: {agent.role}")
    print()
