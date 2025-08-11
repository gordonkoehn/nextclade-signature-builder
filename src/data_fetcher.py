"""
Data Fetcher Module

Handles fetching clade hierarchy, mutation definitions, and display names
from the Nextstrain ncov repository.
"""

import requests
import pandas as pd
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class DataFetcher:
    """Fetches data from Nextstrain GitHub repository."""
    
    BASE_URL = "https://raw.githubusercontent.com/nextstrain/ncov/master/defaults"
    
    def __init__(self, data_dir: str = "data"):
        """Initialize DataFetcher with data directory."""
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        
    def fetch_clade_hierarchy(self) -> pd.DataFrame:
        """Fetch clade hierarchy TSV file."""
        url = f"{self.BASE_URL}/clade_hierarchy.tsv"
        logger.info(f"Fetching clade hierarchy from {url}")
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            
            # Save to local file
            hierarchy_file = self.data_dir / "clade_hierarchy.tsv"
            with open(hierarchy_file, 'w') as f:
                f.write(response.text)
            
            # Load as DataFrame
            df = pd.read_csv(hierarchy_file, sep='\t')
            logger.info(f"Successfully fetched {len(df)} hierarchy entries")
            return df
            
        except requests.RequestException as e:
            logger.error(f"Failed to fetch clade hierarchy: {e}")
            raise
    
    def fetch_clade_mutations(self) -> pd.DataFrame:
        """Fetch clade mutations TSV file."""
        url = f"{self.BASE_URL}/clades.tsv"
        logger.info(f"Fetching clade mutations from {url}")
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            
            # Save to local file
            mutations_file = self.data_dir / "clades.tsv"
            with open(mutations_file, 'w') as f:
                f.write(response.text)
            
            # Load as DataFrame
            df = pd.read_csv(mutations_file, sep='\t')
            logger.info(f"Successfully fetched {len(df)} clade mutation entries")
            return df
            
        except requests.RequestException as e:
            logger.error(f"Failed to fetch clade mutations: {e}")
            raise
    
    def fetch_display_names(self) -> Dict[str, Any]:
        """Fetch clade display names YAML file."""
        url = f"{self.BASE_URL}/clade_display_names.yml"
        logger.info(f"Fetching display names from {url}")
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            
            # Save to local file
            names_file = self.data_dir / "clade_display_names.yml"
            with open(names_file, 'w') as f:
                f.write(response.text)
            
            # Load as YAML
            data = yaml.safe_load(response.text)
            logger.info(f"Successfully fetched display names for {len(data)} entries")
            return data
            
        except requests.RequestException as e:
            logger.error(f"Failed to fetch display names: {e}")
            raise
        except yaml.YAMLError as e:
            logger.error(f"Failed to parse YAML: {e}")
            raise
    
    def fetch_all_data(self) -> Dict[str, Any]:
        """Fetch all required data files."""
        logger.info("Starting to fetch all data from Nextstrain repository")
        
        data = {
            'hierarchy': self.fetch_clade_hierarchy(),
            'mutations': self.fetch_clade_mutations(),
            'display_names': self.fetch_display_names()
        }
        
        logger.info("Successfully fetched all data")
        return data
