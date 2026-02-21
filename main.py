"""
Main Controller - Multi-Agent AI System Orchestrator
=====================================================
This is the central controller that coordinates all agents in the system.

System Architecture:
-------------------
1. Data Agent: Ingests and processes raw data
2. Analysis Agent: Performs analytical computations
3. Report Agent: Generates natural language reports

Data Flow:
----------
Raw Data → Data Agent → Structured Data Objects → Analysis Agent → 
Analytical Results → Report Agent → Decision Support Report

Author: AI System Architect
Purpose: Academic demonstration of Agentic AI architecture
Project: AI-Driven Decision Support System for Energy Consumption & Outage Analysis
"""

import sys
import os

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.data_agent import DataAgent
from agents.analysis_agent import AnalysisAgent
from agents.report_agent import ReportAgent


class MultiAgentController:
    """
    Central controller coordinating the multi-agent system.
    
    Controller Responsibilities:
    - Initialize all agents
    - Coordinate data flow between agents
    - Manage execution sequence
    - Handle errors and logging
    """
    
    def __init__(self):
        """Initialize the controller and all agents."""
        self.name = "Multi-Agent Controller"
        
        # Initialize agents
        print("="*80)
        print("MULTI-AGENT AI SYSTEM INITIALIZATION")
        print("="*80)
        print(f"[{self.name}] Initializing agent ecosystem...")
        print()
        
        self.data_agent = DataAgent()
        self.analysis_agent = AnalysisAgent()
        self.report_agent = ReportAgent()
        
        print(f"[{self.name}] All agents initialized successfully")
        print(f"[{self.name}] System ready for operation")
        print()
    
    def run_system(self, 
                   energy_csv_path: str,
                   outage_json_path: str,
                   unstructured_text_path: str):
        """
        Execute the complete multi-agent workflow.
        
        Workflow Steps:
        1. Data Agent loads and processes all data sources
        2. Analysis Agent performs comprehensive analysis
        3. Report Agent generates decision support report
        4. Display final report to user
        
        Args:
            energy_csv_path: Path to energy consumption CSV
            outage_json_path: Path to outage logs JSON
            unstructured_text_path: Path to unstructured report text
        """
        
        print("="*80)
        print("PHASE 1: DATA INGESTION & PROCESSING")
        print("="*80)
        print()
        
        # Step 1: Data Agent processes all input sources
        print(f"[{self.name}] Activating Data Agent...")
        print()
        
        # Load structured energy data
        energy_records = self.data_agent.load_energy_consumption_csv(energy_csv_path)
        
        # Load structured outage data
        outage_records = self.data_agent.load_outage_logs_json(outage_json_path)
        
        # Parse unstructured report (demonstrates NLP-like capability)
        unstructured_report = self.data_agent.parse_unstructured_report(unstructured_text_path)
        
        print()
        print(f"[{self.name}] Data Agent completed processing")
        print(f"[{self.name}] - Energy records: {len(energy_records)}")
        print(f"[{self.name}] - Outage records: {len(outage_records)}")
        print(f"[{self.name}] - Unstructured data points: {len(unstructured_report.extracted_data)}")
        print()
        
        # Check if data was loaded successfully
        if not energy_records or not outage_records:
            print(f"[{self.name}] ERROR: Insufficient data to proceed")
            return
        
        print("="*80)
        print("PHASE 2: INTELLIGENT ANALYSIS")
        print("="*80)
        print()
        
        # Step 2: Analysis Agent performs comprehensive analysis
        print(f"[{self.name}] Activating Analysis Agent...")
        print()
        
        analysis_results = self.analysis_agent.perform_comprehensive_analysis(
            energy_records,
            outage_records
        )
        
        print()
        print(f"[{self.name}] Analysis Agent completed analysis")
        print()
        
        print("="*80)
        print("PHASE 3: REPORT GENERATION")
        print("="*80)
        print()
        
        # Step 3: Report Agent generates natural language report
        print(f"[{self.name}] Activating Report Agent...")
        print()
        
        decision_report = self.report_agent.generate_report(analysis_results)
        
        print()
        print(f"[{self.name}] Report Agent completed report generation")
        print()
        
        # Step 4: Display the final report
        print("="*80)
        print("PHASE 4: DECISION SUPPORT OUTPUT")
        print("="*80)
        
        self.report_agent.display_report(decision_report)
        
        print()
        print("="*80)
        print("SYSTEM EXECUTION COMPLETED")
        print("="*80)
        print(f"[{self.name}] All agents executed successfully")
        print(f"[{self.name}] Decision support report generated and displayed")
        print()


def main():
    """
    Main entry point for the multi-agent system.
    
    This function demonstrates the complete workflow of the agentic AI system.
    """
    
    # Define data file paths
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, "data")
    
    energy_csv = os.path.join(data_dir, "energy_consumption.csv")
    outage_json = os.path.join(data_dir, "outage_logs.json")
    unstructured_txt = os.path.join(data_dir, "unstructured_report.txt")
    
    # Check if data files exist
    missing_files = []
    for filepath, name in [(energy_csv, "energy_consumption.csv"),
                           (outage_json, "outage_logs.json"),
                           (unstructured_txt, "unstructured_report.txt")]:
        if not os.path.exists(filepath):
            missing_files.append(name)
    
    if missing_files:
        print("ERROR: Missing data files:")
        for file in missing_files:
            print(f"  - {file}")
        print("\nPlease ensure all data files are present in the 'data' directory.")
        return
    
    # Initialize and run the multi-agent system
    controller = MultiAgentController()
    
    controller.run_system(
        energy_csv_path=energy_csv,
        outage_json_path=outage_json,
        unstructured_text_path=unstructured_txt
    )


if __name__ == "__main__":
    main()
