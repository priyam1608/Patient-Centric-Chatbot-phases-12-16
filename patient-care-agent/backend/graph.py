"""Graph workflow for LangGraph integration."""
from typing import Dict, Any

class WorkflowGraph:
    """LangGraph workflow for phase sequencing."""
    
    def __init__(self):
        self.nodes = {}
        self.edges = {}
    
    def add_node(self, node_id: str, handler: callable):
        """Add a node to the graph."""
        self.nodes[node_id] = handler
    
    def add_edge(self, from_node: str, to_node: str):
        """Add an edge between nodes."""
        if from_node not in self.edges:
            self.edges[from_node] = []
        self.edges[from_node].append(to_node)
    
    def execute(self, initial_state: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the workflow graph."""
        state = initial_state
        current_node = "phase12"
        
        while current_node in self.nodes:
            handler = self.nodes[current_node]
            state = handler(state)
            
            if current_node in self.edges:
                current_node = self.edges[current_node][0]
            else:
                break
        
        return state
