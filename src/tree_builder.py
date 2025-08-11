"""
Tree Builder Module

Builds hierarchical tree structures from clade hierarchy data and 
accumulates mutations along paths from root to each node.
"""

import pandas as pd
from typing import Dict, List, Set, Any, Optional
import logging

logger = logging.getLogger(__name__)


class CladeNode:
    """Represents a node in the clade hierarchy tree."""
    
    def __init__(self, name: str, mutations: Optional[List[str]] = None):
        """Initialize a clade node."""
        self.name = name
        self.mutations = mutations or []
        self.children: List['CladeNode'] = []
        self.parent: Optional['CladeNode'] = None
        self.accumulated_mutations: Set[str] = set()
    
    def add_child(self, child: 'CladeNode'):
        """Add a child node."""
        child.parent = self
        self.children.append(child)
    
    def get_path_to_root(self) -> List['CladeNode']:
        """Get the path from this node to the root."""
        path = []
        current = self
        while current:
            path.append(current)
            current = current.parent
        return list(reversed(path))
    
    def accumulate_mutations(self):
        """Accumulate mutations from root to this node."""
        path = self.get_path_to_root()
        self.accumulated_mutations = set()
        
        for node in path:
            self.accumulated_mutations.update(node.mutations)
    
    def __repr__(self) -> str:
        return f"CladeNode(name='{self.name}', mutations={len(self.mutations)}, children={len(self.children)})"


class TreeBuilder:
    """Builds clade hierarchy trees and processes mutation data."""
    
    def __init__(self):
        """Initialize TreeBuilder."""
        self.nodes: Dict[str, CladeNode] = {}
        self.root_nodes: List[CladeNode] = []
    
    def parse_mutations_from_df(self, mutations_df: pd.DataFrame, clade_name: str) -> List[str]:
        """Parse mutations for a specific clade from the dataframe."""
        mutations = []
        
        # Get all rows for this clade
        clade_rows = mutations_df[mutations_df['clade'] == clade_name]
        
        for _, row in clade_rows.iterrows():
            gene = str(row.get('gene', ''))
            site = row.get('site', '')
            alt = row.get('alt', '')
            
            # Skip clade reference rows
            if gene == 'clade':
                continue
            
            # Create mutation string
            if not pd.isna(site) and not pd.isna(alt) and site != '' and alt != '':
                if gene == 'nuc':
                    mutation = f"{gene}:{site}{alt}"
                else:
                    mutation = f"{gene}:{site}{alt}"
                mutations.append(mutation)
        
        return mutations
    
    def build_tree_from_hierarchy(self, hierarchy_df: pd.DataFrame, mutations_df: pd.DataFrame) -> Dict[str, CladeNode]:
        """Build tree structure from hierarchy and mutations data."""
        logger.info("Building tree from hierarchy data")
        
        # Get all clades mentioned (including parents not in the main list)
        all_clades = set(hierarchy_df['clade'].tolist())
        all_parents = set(hierarchy_df['parent'].dropna().tolist())
        all_mentioned_clades = all_clades.union(all_parents)
        
        # First, create all nodes with their mutations
        mutation_map = {}
        for clade_name in all_mentioned_clades:
            mutations = self.parse_mutations_from_df(mutations_df, clade_name)
            mutation_map[clade_name] = mutations
        
        # Create nodes for all mentioned clades
        for clade_name in all_mentioned_clades:
            if clade_name not in self.nodes:
                mutations = mutation_map.get(clade_name, [])
                self.nodes[clade_name] = CladeNode(clade_name, mutations)
        
        # Build hierarchy relationships
        for _, row in hierarchy_df.iterrows():
            child_name = str(row['clade'])
            parent_name = row.get('parent')
            
            if pd.isna(parent_name) or not parent_name:
                # This is a root node
                if child_name in self.nodes:
                    self.root_nodes.append(self.nodes[child_name])
            else:
                # This has a parent
                parent_name = str(parent_name)
                if parent_name in self.nodes and child_name in self.nodes:
                    self.nodes[parent_name].add_child(self.nodes[child_name])
        
        # Also identify any nodes that don't have parents as root nodes
        for node_name, node in self.nodes.items():
            if node.parent is None and node not in self.root_nodes:
                # Check if this node appears as a parent but not as a child
                appears_as_child = any(row['clade'] == node_name for _, row in hierarchy_df.iterrows())
                if not appears_as_child:
                    self.root_nodes.append(node)
        
        logger.info(f"Built tree with {len(self.nodes)} nodes and {len(self.root_nodes)} root nodes")
        return self.nodes
    
    def accumulate_all_mutations(self):
        """Accumulate mutations for all nodes in the tree."""
        logger.info("Accumulating mutations for all nodes")
        
        for node in self.nodes.values():
            node.accumulate_mutations()
        
        logger.info("Completed mutation accumulation")
    
    def get_mutation_summary(self) -> Dict[str, Dict[str, Any]]:
        """Get summary of mutations for each clade."""
        summary = {}
        
        for name, node in self.nodes.items():
            summary[name] = {
                'direct_mutations': list(node.mutations),
                'accumulated_mutations': list(node.accumulated_mutations),
                'parent': node.parent.name if node.parent else None,
                'children': [child.name for child in node.children]
            }
        
        return summary
    
    def print_tree(self, node: Optional[CladeNode] = None, level: int = 0):
        """Print tree structure for debugging."""
        if node is None:
            for root in self.root_nodes:
                self.print_tree(root, 0)
            return
        
        indent = "  " * level
        print(f"{indent}{node.name} ({len(node.mutations)} direct, {len(node.accumulated_mutations)} total)")
        
        for child in node.children:
            self.print_tree(child, level + 1)
