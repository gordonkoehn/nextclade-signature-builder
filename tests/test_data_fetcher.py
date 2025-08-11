"""
Tests for data_fetcher module
"""

import pytest
import pandas as pd
from unittest.mock import Mock, patch
from pathlib import Path
import tempfile
import shutil

from src.data_fetcher import DataFetcher


class TestDataFetcher:
    
    def setup_method(self):
        """Setup test environment."""
        self.temp_dir = tempfile.mkdtemp()
        self.fetcher = DataFetcher(self.temp_dir)
    
    def teardown_method(self):
        """Cleanup test environment."""
        shutil.rmtree(self.temp_dir)
    
    @patch('src.data_fetcher.requests.get')
    def test_fetch_clade_hierarchy_success(self, mock_get):
        """Test successful clade hierarchy fetching."""
        # Mock response
        mock_response = Mock()
        mock_response.text = "clade\tparent_clade\nA\t\nB\tA"
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.fetcher.fetch_clade_hierarchy()
        
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 2
        assert 'clade' in result.columns
        assert 'parent_clade' in result.columns
    
    @patch('src.data_fetcher.requests.get')
    def test_fetch_clade_mutations_success(self, mock_get):
        """Test successful clade mutations fetching."""
        # Mock response
        mock_response = Mock()
        mock_response.text = "clade\tgene\tnuc\nA\tS:D614G\tC241T"
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.fetcher.fetch_clade_mutations()
        
        assert isinstance(result, pd.DataFrame)
        assert len(result) == 1
        assert 'clade' in result.columns
    
    @patch('src.data_fetcher.requests.get')
    def test_fetch_display_names_success(self, mock_get):
        """Test successful display names fetching."""
        # Mock response
        mock_response = Mock()
        mock_response.text = "A: Alpha\nB: Beta"
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        result = self.fetcher.fetch_display_names()
        
        assert isinstance(result, dict)
    
    def test_data_directory_creation(self):
        """Test that data directory is created."""
        new_dir = Path(self.temp_dir) / "new_data"
        fetcher = DataFetcher(str(new_dir))
        
        assert new_dir.exists()
        assert new_dir.is_dir()
