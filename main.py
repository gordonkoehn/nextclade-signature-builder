#!/usr/bin/env python3
"""
Main script for Nextclade Signature Builder

Fetches SARS-CoV-2 clade data from Nextstrain and generates mutation matrices.
"""

import logging
import argparse
from pathlib import Path
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from data_fetcher import DataFetcher
from tree_builder import TreeBuilder
from matrix_generator import MatrixGenerator


def setup_logging(level: str = "INFO"):
    """Setup logging configuration."""
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def main():
    """Main execution function."""
    parser = argparse.ArgumentParser(description='Build mutation matrices from Nextstrain clade data')
    parser.add_argument('--data-dir', default='data', help='Directory to store downloaded data')
    parser.add_argument('--output-dir', default='output', help='Directory to store output matrices')
    parser.add_argument('--log-level', default='INFO', choices=['DEBUG', 'INFO', 'WARNING', 'ERROR'],
                       help='Logging level')
    parser.add_argument('--prefix', default='mutation_matrix', help='Prefix for output files')
    
    args = parser.parse_args()
    
    # Setup logging
    setup_logging(args.log_level)
    logger = logging.getLogger(__name__)
    
    try:
        logger.info("Starting Nextclade Signature Builder")
        
        # Step 1: Fetch data
        logger.info("Step 1: Fetching data from Nextstrain repository")
        fetcher = DataFetcher(args.data_dir)
        data = fetcher.fetch_all_data()
        
        # Step 2: Build tree
        logger.info("Step 2: Building clade hierarchy tree")
        builder = TreeBuilder()
        nodes = builder.build_tree_from_hierarchy(data['hierarchy'], data['mutations'])
        builder.accumulate_all_mutations()
        
        # Print tree structure for debugging
        logger.info("Clade tree structure:")
        builder.print_tree()
        
        # Step 3: Generate matrices
        logger.info("Step 3: Generating mutation matrices")
        generator = MatrixGenerator(args.output_dir)
        
        # Load display names for clade labeling
        generator.load_display_names(data['display_names'])
        
        clade_summary = builder.get_mutation_summary()
        binary_matrix = generator.create_binary_matrix(clade_summary)
        summary_matrix = generator.create_summary_matrix(clade_summary)
        
        # Step 4: Save results
        logger.info("Step 4: Saving results")
        files = generator.save_matrices(binary_matrix, summary_matrix, args.prefix)
        
        # Generate and save statistics
        stats = generator.generate_statistics(binary_matrix)
        stats_file = generator.save_statistics(stats)
        
        # Print summary
        logger.info("=== RESULTS SUMMARY ===")
        logger.info(f"Generated transposed matrix: {stats['total_mutations']} mutations × {stats['total_clades']} clades")
        logger.info(f"Matrix sparsity: {stats['matrix_sparsity']:.3f}")
        logger.info(f"Average mutations per clade: {stats['avg_mutations_per_clade']:.2f}")
        logger.info("\nOutput files:")
        for file_type, filepath in files.items():
            logger.info(f"  {file_type}: {filepath}")
        logger.info(f"  statistics: {stats_file}")
        
        logger.info("Nextclade Signature Builder completed successfully!")
        
    except Exception as e:
        logger.error(f"Error occurred: {e}")
        raise


if __name__ == "__main__":
    main()
