<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

This is a Python project for analyzing SARS-CoV-2 clade hierarchies and mutation signatures from Nextstrain data.

## Project Overview
- Fetches clade hierarchy, mutation definitions, and display names from Nextstrain's ncov repository
- Builds a hierarchical tree structure to determine cumulative mutations for each variant
- Generates a mutation/variant matrix for signature analysis

## Development Guidelines
- Use Python 3.8+ with modern package management
- Follow PEP 8 style guidelines
- Include type hints where appropriate
- Use pandas for data manipulation and analysis
- Use requests for HTTP data fetching
- Include comprehensive error handling
- Write clear documentation and docstrings

## Project Structure
- `src/` - Main source code (data_fetcher.py, tree_builder.py, matrix_generator.py)
- `data/` - Downloaded and processed data files
- `output/` - Generated matrices and results
- `tests/` - Unit tests
- `main.py` - Main execution script
- `requirements.txt` - Python dependencies
- `README.md` - Project documentation

## Key Features
1. Data fetching from Nextstrain GitHub repository
2. Hierarchical tree construction with proper parent-child relationships
3. Mutation accumulation along lineages
4. Binary matrix generation (167 mutations × 52 clades, transposed format)
5. Clade display name resolution (e.g., 20I → 20I (Alpha))
6. Simplified mutation labeling (e.g., nuc:14408T → 14408T)
7. Statistical analysis and CSV output formats

## Status: COMPLETED
- ✅ All components implemented and tested
- ✅ Hierarchical tree correctly built with 1 root (19A) and proper lineage relationships
- ✅ Mutation accumulation working correctly (24 max mutations per clade)
- ✅ Multiple output formats generated
- ✅ Comprehensive statistics and logging
- ✅ Unit tests passing
- ✅ VS Code task configured for easy execution
