"""
canvas_widget.py

Central canvas widget.
"""

from PySide6.QtWidgets import QWidget, QVBoxLayout

from app.graph.commands import (
    AddNodeCommand,
    DeleteNodeCommand,
)
from app.graph.models.node_model import NodeModel
from app.graph.nodes.node_item import NodeItem
from app.graph.scene.graphics_scene import GraphicsScene
from app.graph.view.graphics_view import GraphicsView


class CanvasWidget(QWidget):

    def __init__(self, undo_stack, parent=None):
        super().__init__(parent)

        self.undo_stack = undo_stack

        self._node_counter = 1

        self._create_widgets()
        self._create_layout()

    def _create_widgets(self):

        self.scene = GraphicsScene()
        self.view = GraphicsView(self.scene)

    def _create_layout(self):

        layout = QVBoxLayout()

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        layout.addWidget(self.view)

        self.setLayout(layout)

    # --------------------------------------------------

    def add_node(self):

        model = NodeModel(
            name=f"Node {self._node_counter}",
            x=40 * self._node_counter,
            y=40 * self._node_counter,
        )

        node = NodeItem(model)

        command = AddNodeCommand(
            self.scene,
            node,
        )

        self.undo_stack.push(command)

        self._node_counter += 1

    # --------------------------------------------------

    def delete_selected(self):

        items = self.scene.selectedItems()

        if not items:
            return

        command = DeleteNodeCommand(
            self.scene,
            items,
        )

        self.undo_stack.push(command)

    # --------------------------------------------------

    def graphics_scene(self):
        return self.scene

    def graphics_view(self):
        return self.view