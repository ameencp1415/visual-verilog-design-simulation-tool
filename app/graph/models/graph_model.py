"""
Graph Model.

Owns all nodes and connections in the graph.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .connection_model import ConnectionModel
from .node_model import NodeModel


@dataclass(slots=True)
class GraphModel:
    """
    Root graph model.

    Owns every node and connection.
    """

    nodes: list[NodeModel] = field(default_factory=list)

    connections: list[ConnectionModel] = field(default_factory=list)

    # ---------------------------------------------------------
    # Nodes
    # ---------------------------------------------------------

    def add_node(
        self,
        node: NodeModel,
    ) -> None:

        if node not in self.nodes:
            self.nodes.append(node)

    def remove_node(
        self,
        node: NodeModel,
    ) -> None:

        if node not in self.nodes:
            return

        # Remove every connection belonging to this node

        for port in node.ports:

            for connection in port.connections.copy():
                self.remove_connection(connection)

        self.nodes.remove(node)

    # ---------------------------------------------------------
    # Connections
    # ---------------------------------------------------------

    def add_connection(
        self,
        connection: ConnectionModel,
    ) -> bool:

        if not connection.is_valid():
            return False

        if connection not in self.connections:

            connection.connect()

            self.connections.append(connection)

        return True

    def remove_connection(
        self,
        connection: ConnectionModel,
    ) -> None:

        if connection in self.connections:

            connection.disconnect()

            self.connections.remove(connection)

    # ---------------------------------------------------------
    # Queries
    # ---------------------------------------------------------

    def find_node(
        self,
        node_id: str,
    ) -> NodeModel | None:

        for node in self.nodes:

            if node.id == node_id:
                return node

        return None

    def clear(self) -> None:
        """
        Remove everything from the graph.
        """

        for connection in self.connections.copy():
            self.remove_connection(connection)

        self.nodes.clear()

    # ---------------------------------------------------------

    @property
    def node_count(self) -> int:
        return len(self.nodes)

    @property
    def connection_count(self) -> int:
        return len(self.connections)