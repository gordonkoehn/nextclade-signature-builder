"""
Matrix Generator Module

Generates mutation/variant matrices from processed clade tree data.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Set, Any
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class MatrixGenerator:
    """Generates mutation/variant matrices from clade data."""
    
    def __init__(self, output_dir: str = "output"):
        """Initialize MatrixGenerator with output directory."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def extract_all_mutations(self, clade_summary: Dict[str, Dict[str, Any]]) -> Set[str]:
        """Extract all unique mutations from all clades."""
        all_mutations = set()
        
        for clade_data in clade_summary.values():
            all_mutations.update(clade_data['accumulated_mutations'])
        
        logger.info(f"Found {len(all_mutations)} unique mutations across all clades")
        return all_mutations
    
    def create_binary_matrix(self, clade_summary: Dict[str, Dict[str, Any]]) -> pd.DataFrame:
        """Create binary mutation/variant matrix."""
        logger.info("Creating binary mutation/variant matrix")
        
        # Get all unique mutations
        all_mutations = sorted(list(self.extract_all_mutations(clade_summary)))
        clades = sorted(list(clade_summary.keys()))
        
        # Create binary matrix
        matrix_data = []
        for clade in clades:
            clade_mutations = set(clade_summary[clade]['accumulated_mutations'])
            row = [1 if mutation in clade_mutations else 0 for mutation in all_mutations]
            matrix_data.append(row)
        
        # Create DataFrame
        df = pd.DataFrame(matrix_data, index=clades, columns=all_mutations)
        
        logger.info(f"Created matrix with {len(clades)} clades and {len(all_mutations)} mutations")
        return df
    
    def create_summary_matrix(self, clade_summary: Dict[str, Dict[str, Any]]) -> pd.DataFrame:
        """Create summary matrix with clade information."""
        logger.info("Creating clade summary matrix")
        
        summary_data = []
        for clade, data in clade_summary.items():
            summary_data.append({
                'clade': clade,
                'parent': data['parent'],
                'direct_mutations_count': len(data['direct_mutations']),
                'total_mutations_count': len(data['accumulated_mutations']),
                'children_count': len(data['children']),
                'direct_mutations': ', '.join(data['direct_mutations']),
                'accumulated_mutations': ', '.join(data['accumulated_mutations'])
            })
        
        df = pd.DataFrame(summary_data)
        logger.info(f"Created summary for {len(df)} clades")
        return df
    
    def save_matrices(self, binary_matrix: pd.DataFrame, summary_matrix: pd.DataFrame, 
                     prefix: str = "mutation_matrix") -> Dict[str, str]:
        """Save matrices to files."""
        logger.info("Saving matrices to files")
        
        # Save binary matrix
        binary_file = self.output_dir / f"{prefix}_binary.csv"
        binary_matrix.to_csv(binary_file)
        
        # Save summary matrix
        summary_file = self.output_dir / f"{prefix}_summary.csv"
        summary_matrix.to_csv(summary_file, index=False)
        
        files = {
            'binary_csv': str(binary_file),
            'summary_csv': str(summary_file)
        }
        
        logger.info(f"Saved matrices to: {', '.join(files.values())}")
        return files
    
    def generate_statistics(self, binary_matrix: pd.DataFrame) -> Dict[str, Any]:
        """Generate statistics about the mutation matrix."""
        stats = {
            'total_clades': len(binary_matrix.index),
            'total_mutations': len(binary_matrix.columns),
            'matrix_sparsity': (binary_matrix == 0).sum().sum() / (binary_matrix.shape[0] * binary_matrix.shape[1]),
            'avg_mutations_per_clade': binary_matrix.sum(axis=1).mean(),
            'max_mutations_per_clade': binary_matrix.sum(axis=1).max(),
            'min_mutations_per_clade': binary_matrix.sum(axis=1).min(),
            'most_common_mutations': binary_matrix.sum(axis=0).nlargest(10).to_dict(),
            'least_common_mutations': binary_matrix.sum(axis=0).nsmallest(10).to_dict()
        }
        
        logger.info(f"Generated statistics: {stats['total_clades']} clades, {stats['total_mutations']} mutations")
        return stats
    
    def save_statistics(self, stats: Dict[str, Any], filename: str = "matrix_statistics.txt") -> str:
        """Save statistics to a text file."""
        stats_file = self.output_dir / filename
        
        with open(stats_file, 'w') as f:
            f.write("Mutation Matrix Statistics\n")
            f.write("=" * 30 + "\n\n")
            
            f.write(f"Total Clades: {stats['total_clades']}\n")
            f.write(f"Total Mutations: {stats['total_mutations']}\n")
            f.write(f"Matrix Sparsity: {stats['matrix_sparsity']:.3f}\n")
            f.write(f"Average Mutations per Clade: {stats['avg_mutations_per_clade']:.2f}\n")
            f.write(f"Max Mutations per Clade: {stats['max_mutations_per_clade']}\n")
            f.write(f"Min Mutations per Clade: {stats['min_mutations_per_clade']}\n\n")
            
            f.write("Most Common Mutations:\n")
            for mutation, count in stats['most_common_mutations'].items():
                f.write(f"  {mutation}: {count} clades\n")
            
            f.write("\nLeast Common Mutations:\n")
            for mutation, count in stats['least_common_mutations'].items():
                f.write(f"  {mutation}: {count} clades\n")
        
        logger.info(f"Saved statistics to {stats_file}")
        return str(stats_file)
