"""
Data Agent - Autonomous Data Ingestion & Processing Agent
==========================================================
Role: Ingest, clean, normalize, and unify structured and unstructured data

Responsibilities:
1. Load structured data from CSV and JSON files
2. Parse unstructured text reports using regex and NLP patterns
3. Clean and normalize data formats
4. Output standardized data objects for downstream agents

Author: AI System Architect
Purpose: Academic demonstration of Agentic AI architecture
"""

import pandas as pd
import json
import re
from datetime import datetime
from typing import List, Tuple, Dict
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.data_models import EnergyRecord, OutageRecord, UnstructuredReport
from utils.data_normalizer import detect_and_normalize


class DataAgent:
    """
    Autonomous agent responsible for data ingestion and preprocessing.
    
    Agent Characteristics:
    - Autonomy: Independently handles data loading and parsing
    - Role Clarity: Focused solely on data preparation
    - Communication: Outputs standardized data objects to other agents
    """
    
    def __init__(self):
        """Initialize the Data Agent."""
        self.name = "Data Agent"
        self.role = "Data Ingestion & Processing"
        self.energy_data = []
        self.outage_data = []
        self.unstructured_data = []
        
    def log(self, message: str):
        """Log agent activity for transparency."""
        print(f"[{self.name}] {message}")
    
    def load_energy_consumption_csv(self, filepath: str) -> List[EnergyRecord]:
        """
        Load structured energy consumption data from CSV.
        
        Args:
            filepath: Path to CSV file with columns: date, region, demand_mw
            
        Returns:
            List of EnergyRecord objects
        """
        self.log(f"Loading energy consumption data from {filepath}")
        
        try:
            df = pd.read_csv(filepath)

            # Use the flexible normalizer to detect columns and convert to
            # standard `date`, `region`, `demand_mw` schema. This makes the
            # ingestion robust to different column names and units.
            norm = detect_and_normalize(df)

            # Convert to EnergyRecord objects
            energy_records = []
            for _, row in norm.iterrows():
                try:
                    record = EnergyRecord(
                        date=row['date'],
                        region=row['region'],
                        demand_mw=float(row['demand_mw'])
                    )
                    energy_records.append(record)
                except Exception:
                    # Skip rows that cannot be converted
                    continue

            self.energy_data = energy_records
            self.log(f"Successfully loaded {len(energy_records)} energy consumption records (normalized)")
            return energy_records

        except Exception as e:
            self.log(f"ERROR loading CSV: {e}")
            return []
    
    def load_outage_logs_json(self, filepath: str) -> List[OutageRecord]:
        """
        Load structured outage data from JSON.
        
        Args:
            filepath: Path to JSON file with outage information
            
        Returns:
            List of OutageRecord objects
        """
        self.log(f"Loading outage logs from {filepath}")
        
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            outage_records = []
            
            # Handle both list and dict JSON structures
            if isinstance(data, list):
                outages_list = data
            elif isinstance(data, dict) and 'outages' in data:
                outages_list = data['outages']
            else:
                outages_list = [data]
            
            for item in outages_list:
                # Normalize region names
                region = item.get('region', '').strip().title()
                outage_count = int(item.get('outage_count', 0))
                total_duration = float(item.get('total_duration_hours', 0))
                individual = item.get('individual_durations', [])
                
                record = OutageRecord(
                    region=region,
                    outage_count=outage_count,
                    total_duration_hours=total_duration,
                    individual_durations=individual
                )
                outage_records.append(record)
            
            self.outage_data = outage_records
            self.log(f"Successfully loaded {len(outage_records)} outage records")
            return outage_records
            
        except Exception as e:
            self.log(f"ERROR loading JSON: {e}")
            return []
    
    def parse_unstructured_report(self, filepath: str) -> UnstructuredReport:
        """
        Parse unstructured text reports using regex patterns.
        
        This method demonstrates NLP-like capabilities using pattern matching
        to extract structured information from natural language text.
        
        Args:
            filepath: Path to text file containing outage report
            
        Returns:
            UnstructuredReport object with extracted data
        """
        self.log(f"Parsing unstructured report from {filepath}")
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                text = f.read()
            
            extracted_data = {}
            
            # Pattern 1: Extract date mentions (e.g., "31st December", "December 31")
            date_patterns = [
                r'(\d{1,2}(?:st|nd|rd|th)?\s+(?:January|February|March|April|May|June|July|August|September|October|November|December))',
                r'((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2}(?:st|nd|rd|th)?)'
            ]
            
            for pattern in date_patterns:
                match = re.search(pattern, text, re.IGNORECASE)
                if match:
                    extracted_data['mentioned_date'] = match.group(1)
                    break
            
            # Pattern 2: Extract region and outage information
            # Example: "North region experienced two outages lasting one hour each"
            region_outage_pattern = r'(\w+)\s+region\s+(?:experienced|had)\s+(\w+)\s+outage(?:s)?\s+(?:lasting|of|with)?\s*(\w+\s+\w+(?:\s+\w+)?)'
            matches = re.findall(region_outage_pattern, text, re.IGNORECASE)
            
            regional_info = {}
            for match in matches:
                region = match[0].strip().title()
                count_word = match[1].lower()
                duration_phrase = match[2]
                
                # Convert word numbers to digits
                count = self._word_to_number(count_word)
                
                # Extract duration information
                duration = self._extract_duration(duration_phrase)
                
                regional_info[region] = {
                    'outage_count': count,
                    'duration_info': duration_phrase,
                    'estimated_duration': duration
                }
            
            extracted_data['regional_outages'] = regional_info
            
            # Pattern 3: Extract specific duration mentions
            # Example: "lasting five hours", "downtime of 2 hours"
            duration_pattern = r'(?:lasting|of|downtime of|for)\s+(\w+|\d+)\s+hour(?:s)?'
            duration_matches = re.findall(duration_pattern, text, re.IGNORECASE)
            
            durations = []
            for match in duration_matches:
                hours = self._word_to_number(match)
                if hours:
                    durations.append(hours)
            
            extracted_data['mentioned_durations'] = durations
            
            report = UnstructuredReport(
                raw_text=text,
                extracted_data=extracted_data
            )
            
            self.unstructured_data.append(report)
            self.log(f"Successfully parsed unstructured report with {len(extracted_data)} data points")
            return report
            
        except Exception as e:
            self.log(f"ERROR parsing unstructured report: {e}")
            return UnstructuredReport(raw_text="", extracted_data={})
    
    def _word_to_number(self, word: str) -> int:
        """Convert word numbers to integers."""
        word_map = {
            'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
            'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
            'ten': 10, 'single': 1, 'a': 1, 'an': 1
        }
        
        word_lower = word.strip().lower()
        
        # Try direct conversion if it's already a number
        try:
            return int(word_lower)
        except ValueError:
            pass
        
        # Try word map
        return word_map.get(word_lower, 0)
    
    def _extract_duration(self, text: str) -> float:
        """Extract duration in hours from text."""
        # Look for number + hour pattern
        match = re.search(r'(\w+|\d+(?:\.\d+)?)\s+hour', text, re.IGNORECASE)
        if match:
            num_str = match.group(1)
            hours = self._word_to_number(num_str)
            return float(hours) if hours else 0.0
        return 0.0
    
    def get_all_energy_data(self) -> List[EnergyRecord]:
        """Return all loaded energy data."""
        return self.energy_data
    
    def get_all_outage_data(self) -> List[OutageRecord]:
        """Return all loaded outage data."""
        return self.outage_data
    
    def get_unstructured_insights(self) -> List[UnstructuredReport]:
        """Return all parsed unstructured data."""
        return self.unstructured_data


# Agent demonstration
if __name__ == "__main__":
    print("="*60)
    print("DATA AGENT - Standalone Test")
    print("="*60)
    
    agent = DataAgent()
    agent.log("Agent initialized and ready")
    agent.log(f"Role: {agent.role}")
    print()
