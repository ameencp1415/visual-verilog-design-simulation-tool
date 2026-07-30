from uuid import uuid4

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout
)

from app.ui.canvas.graphics_scene import GraphicsScene
from app.ui.canvas.graphics_view import GraphicsView
from app.ui.canvas.node_factory import NodeFactory
from app.ui.canvas.node_item import NodeItem
from app.ui.canvas.wire_item import WireItem

# -------------------------
# New Circuit Model Imports
# -------------------------
from app.circuit.circuit_graph import CircuitGraph
from app.circuit.circuit_node import CircuitNode
from app.circuit.circuit_port import CircuitPort


class CanvasWidget(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.module_manager = None

        # -------------------------
        # Logical Circuit
        # -------------------------
        self.circuit_graph = CircuitGraph()

        # Maps graphics node -> circuit node id
        self.node_map = {}

        self.scene = GraphicsScene()

        self.view = GraphicsView(
            self.scene,
            self
        )

        layout = QVBoxLayout()

        layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        layout.addWidget(
            self.view
        )

        self.setLayout(layout)

    # -----------------------------------------------------

    def set_module_manager(self, manager):

        self.module_manager = manager

    # -----------------------------------------------------

    def _create_circuit_node(self, module, x, y):

        node_id = str(uuid4())

        circuit_node = CircuitNode(
            id=node_id,
            module_name=module.name,
            instance_name=f"{module.name}_{len(self.circuit_graph.nodes)+1}",
            x=x,
            y=y
        )

        for port in module.ports:

            circuit_port = CircuitPort(
                name=port.name,
                direction=port.direction,
                width=getattr(port, "width", 1)
            )

            circuit_node.add_port(circuit_port)

        self.circuit_graph.add_node(circuit_node)

        return circuit_node

    # -----------------------------------------------------

    def drop_module(self, module_name, x, y):

        if self.module_manager is None:
            return

        module = self.module_manager.get_module(module_name)

        if module is None:
            return

        # -------------------------
        # Create Graphics Node
        # -------------------------
        node = NodeFactory.create_from_module(module)

        node.setPos(x, y)

        self.scene.addItem(node)

        # -------------------------
        # Create Logical Node
        # -------------------------
        circuit_node = self._create_circuit_node(
            module,
            x,
            y
        )

        self.node_map[node] = circuit_node.id

    # -----------------------------------------------------

    def add_node(self, title, x, y):

        node = NodeItem(title)

        node.setPos(x, y)

        self.scene.addItem(node)

        return node

    # -----------------------------------------------------

    def add_module_node(self, module, x, y):

        node = NodeFactory.create_from_module(module)

        node.setPos(x, y)

        self.scene.addItem(node)

        circuit_node = self._create_circuit_node(
            module,
            x,
            y
        )

        self.node_map[node] = circuit_node.id

        return node

    # -----------------------------------------------------

    def add_wire(self, start, end):

        wire = WireItem(start, end)

        self.scene.addItem(wire)

        return wire

    # -----------------------------------------------------

    def clear_canvas(self):

        self.scene.clear()

        self.circuit_graph.clear()

        self.node_map.clear()

    # -----------------------------------------------------

    def get_circuit_graph(self):

        return self.circuit_graph