"""
graph_document.py

Owns the GraphModel for the current design.

The document is the single source of truth for every node
and connection in the editor.
"""

from __future__ import annotations

from app.graph.models.graph_model import GraphModel
from app.graph.models.node_model import NodeModel
from app.graph.models.connection_model import ConnectionModel


class GraphDocument:
    """
    Owns one GraphModel.

    Future responsibilities:
        - Save / Load
        - Dirty flag
        - File path
        - Selection state
        - Validation
    """

    def __init__(self):

        self.graph = GraphModel()

    # ---------------------------------------------------------
    # Nodes
    # ---------------------------------------------------------

    def add_node(
        self,
        node: NodeModel,
    ) -> None:

        self.graph.add_node(node)

    def remove_node(
        self,
        node: NodeModel,
    ) -> None:

        self.graph.remove_node(node)

    # ---------------------------------------------------------
    # Connections
    # ---------------------------------------------------------

    def add_connection(
        self,
        connection: ConnectionModel,
    ) -> bool:

        return self.graph.add_connection(connection)

    def remove_connection(
        self,
        connection: ConnectionModel,
    ) -> None:

        self.graph.remove_connection(connection)

    # ---------------------------------------------------------

    def clear(self):

        self.graph.clear()

    # ---------------------------------------------------------

    @property
    def model(self):

        return self.graph