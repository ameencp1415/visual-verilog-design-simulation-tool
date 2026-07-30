from .circuit_node import CircuitNode
from .circuit_connection import CircuitConnection
from .circuit_net import CircuitNet


class CircuitGraph:
    """
    Complete logical representation of the circuit.

    This model is independent of the GUI.
    """

    def __init__(self):

        self.nodes: dict[str, CircuitNode] = {}

        self.connections: dict[str, CircuitConnection] = {}

        self.nets: dict[str, CircuitNet] = {}

    # ----------------------------------------------------

    def add_node(self, node: CircuitNode):

        self.nodes[node.id] = node

    # ----------------------------------------------------

    def remove_node(self, node_id: str):

        self.nodes.pop(node_id, None)

    # ----------------------------------------------------

    def get_node(self, node_id: str):

        return self.nodes.get(node_id)

    # ----------------------------------------------------

    def add_connection(self, connection: CircuitConnection):

        self.connections[connection.id] = connection

    # ----------------------------------------------------

    def remove_connection(self, connection_id: str):

        self.connections.pop(connection_id, None)

    # ----------------------------------------------------

    def clear(self):

        self.nodes.clear()

        self.connections.clear()

        self.nets.clear()