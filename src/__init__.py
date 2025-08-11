"""
Nextclade Signature Builder

A Python tool to fetch SARS-CoV-2 clade hierarchy and mutation data from Nextstrain,
build hierarchical trees, and generate mutation/variant matrices.
"""

from .data_fetcher import DataFetcher
from .tree_builder import TreeBuilder
from .matrix_generator import MatrixGenerator

__version__ = "0.1.0"
__all__ = ["DataFetcher", "TreeBuilder", "MatrixGenerator"]
