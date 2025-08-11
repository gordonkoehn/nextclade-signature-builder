# Nextclade Signature Builder

A Python tool to fetch SARS-CoV-2 clade hierarchy and mutation data from Nextstrain, build hierarchical trees, and generate mutation/variant matrices for signature analysis.

## Overview

This project fetches data from the [Nextstrain ncov repository](https://github.com/nextstrain/ncov) and processes it to create comprehensive mutation matrices that can be used for variant signature analysis.

### Data Sources

The tool fetches three key files from Nextstrain:

1. **Clade Hierarchy** (`clade_hierarchy.tsv`) - Defines the hierarchical relationships between clades
2. **Clade Mutations** (`clades.tsv`) - Defines the specific mutations for each clade
3. **Display Names** (`clade_display_names.yml`) - Human-readable names for clades

### Features

- **Automatic Data Fetching**: Downloads the latest data from Nextstrain GitHub repository
- **Tree Construction**: Builds hierarchical tree structures from clade relationships
- **Mutation Accumulation**: Calculates cumulative mutations along lineage paths
- **Matrix Generation**: Creates binary mutation/variant matrices
- **Multiple Output Formats**: Saves results in CSV formats
- **Statistical Analysis**: Generates comprehensive statistics about the mutation landscape

## Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install -r requirements.txt
```

### Requirements

- Python 3.8+
- pandas >= 2.0.0
- requests >= 2.31.0
- pyyaml >= 6.0
- numpy >= 1.24.0
- pytest >= 7.0.0 (for testing)

## Usage

### Basic Usage

Run the tool with default settings:

```bash
python main.py
```

### Advanced Usage

Customize directories and output:

```bash
python main.py --data-dir ./data --output-dir ./results --prefix covid_mutations --log-level DEBUG
```

### Command Line Options

- `--data-dir`: Directory to store downloaded data (default: `data`)
- `--output-dir`: Directory to store output matrices (default: `output`)
- `--prefix`: Prefix for output files (default: `mutation_matrix`)
- `--log-level`: Logging level (DEBUG, INFO, WARNING, ERROR)

## Output Files

The tool generates several output files:

1. **Binary Matrix** (`*_binary.csv`): Transposed binary matrix where rows are mutations (simplified format like "14408T") and columns are clades with display names (like "20I (Alpha)")
2. **Summary Matrix** (`*_summary.csv`): Detailed information about each clade including parent relationships and mutation counts
3. **Statistics** (`matrix_statistics.txt`): Comprehensive statistics about the mutation landscape

## Project Structure

```
nextclade-signature-builder/
├── src/                          # Source code
│   ├── __init__.py
│   ├── data_fetcher.py          # Data fetching from Nextstrain
│   ├── tree_builder.py          # Tree construction and mutation accumulation
│   └── matrix_generator.py      # Matrix generation and statistics
├── data/                        # Downloaded data files (created automatically)
├── output/                      # Generated matrices and results (created automatically)
├── tests/                       # Unit tests
├── main.py                      # Main execution script
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## How It Works

1. **Data Fetching**: The `DataFetcher` class downloads the latest clade hierarchy, mutation definitions, and display names from the Nextstrain GitHub repository.

2. **Tree Building**: The `TreeBuilder` class constructs a hierarchical tree structure representing clade relationships and accumulates mutations along each lineage path from root to leaf.

3. **Matrix Generation**: The `MatrixGenerator` class creates binary matrices where each row represents a mutation (simplified format) and each column represents a clade (with display names), with 1 indicating the presence of that mutation in the clade's signature.

4. **Analysis**: Statistical analysis provides insights into mutation patterns, clade diversity, and matrix properties.

## Example Output

The binary matrix will look like this:

```
                19A  20I (Alpha)  20H (Beta)  21A (Delta)  ...
14408T           1           1            1            1   ...
8782C            1           1            1            1   ...
23403G           1           1            1            1   ...
10097A           0           0            0            0   ...
...
```

## Development

### Running Tests

```bash
pytest tests/
```

### Adding New Features

The modular design makes it easy to extend:

- Add new data sources in `data_fetcher.py`
- Modify tree algorithms in `tree_builder.py`
- Create new output formats in `matrix_generator.py`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Acknowledgments

- Data provided by [Nextstrain](https://nextstrain.org/)
- SARS-CoV-2 analysis pipeline maintained by the [Nextstrain team](https://github.com/nextstrain/ncov)
