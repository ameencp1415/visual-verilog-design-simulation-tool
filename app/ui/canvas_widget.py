"""
canvas_widget.py

Central canvas widget.
"""

from PySide6.QtWidgets import QVBoxLayout, QWidget

from app.graph.commands import (
    AddNodeCommand,
    DeleteNodeCommand,
)

from app.graph.models.node_model import NodeModel
from app.graph.models.port_model import (
    PortModel as GraphPortModel,
)
from app.graph.models.enums import (
    PortDirection as GraphPortDirection,
)

from app.graph.nodes.node_item import NodeItem
from app.graph.scene.graphics_scene import GraphicsScene
from app.graph.view.graphics_view import GraphicsView


class CanvasWidget(QWidget):

    DUPLICATE_OFFSET = 30

    def __init__(
        self,
        undo_stack,
        clipboard,
        parent=None,
    ):

        super().__init__(parent)

        self.undo_stack = undo_stack

        self.clipboard = clipboard

        self.repository = None

        self._node_counter = 1

        self._create_widgets()

        self._create_layout()

    # --------------------------------------------------
    # Repository
    # --------------------------------------------------

    def set_repository(
        self,
        repository,
    ):

        self.repository = repository

    # --------------------------------------------------
    # Widgets
    # --------------------------------------------------

    def _create_widgets(self):

        self.scene = GraphicsScene()

        self.view = GraphicsView(
            self.scene,
            self,
        )

    # --------------------------------------------------

    def _create_layout(self):

        layout = QVBoxLayout()

        layout.setContentsMargins(
            0,
            0,
            0,
            0,
        )

        layout.setSpacing(
            0
        )

        layout.addWidget(
            self.view
        )

        self.setLayout(
            layout
        )

    # --------------------------------------------------
    # Module Placement
    # --------------------------------------------------

    def create_module_node(
        self,
        module_name,
        x,
        y,
    ):

        if self.repository is None:
            return

        module = self.repository.get_module(
            module_name
        )

        if module is None:
            return


        node_model = NodeModel(
            name=module.name,
            instance_name=f"u{self._node_counter}",
            module=module,
            x=x,
            y=y,
        )


        #
        # HDL Port -> Graph Port
        #

        for port in module.ports:

            graph_port = GraphPortModel(
                name=port.name,
                direction=GraphPortDirection[
                    port.direction.name
                ],
            )

            node_model.add_port(
                graph_port
            )


        #
        # Add to logical graph
        #

        self.scene.graph_model.add_node(
            node_model
        )


        #
        # Create visual node
        #

        node = NodeItem(
            node_model
        )


        self.undo_stack.push(
            AddNodeCommand(
                self.scene,
                node,
            )
        )


        self._node_counter += 1


    # --------------------------------------------------
    # Manual Node
    # --------------------------------------------------

    def add_node(self):

        model = NodeModel(
            name=f"Node {self._node_counter}",
            instance_name=f"u{self._node_counter}",
            x=40 * self._node_counter,
            y=40 * self._node_counter,
        )


        #
        # Add backend node
        #

        self.scene.graph_model.add_node(
            model
        )


        node = NodeItem(
            model
        )


        self.undo_stack.push(
            AddNodeCommand(
                self.scene,
                node,
            )
        )


        self._node_counter += 1


    # --------------------------------------------------

    def delete_selected(self):

        items = self.scene.selectedItems()

        if items:

            self.undo_stack.push(
                DeleteNodeCommand(
                    self.scene,
                    items,
                )
            )


    # --------------------------------------------------
    # Clipboard
    # --------------------------------------------------

    def copy_selected(self):

        models = []

        for item in self.scene.selectedItems():

            if hasattr(
                item,
                "node_model",
            ):

                models.append(
                    item.node_model
                )

        self.clipboard.copy_nodes(
            models
        )


    def cut_selected(self):

        self.copy_selected()

        self.delete_selected()


    def paste(self):

        pasted = self.clipboard.paste_nodes()

        if not pasted:
            return


        self.scene.clearSelection()


        for model in pasted:

            model.x += self.DUPLICATE_OFFSET

            model.y += self.DUPLICATE_OFFSET


            self.scene.graph_model.add_node(
                model
            )


            node = NodeItem(
                model
            )


            self.undo_stack.push(
                AddNodeCommand(
                    self.scene,
                    node,
                )
            )


            node.setSelected(
                True
            )


    def duplicate_selected(self):

        self.copy_selected()

        self.paste()


    # --------------------------------------------------

    def graphics_scene(self):

        return self.scene


    def graphics_view(self):

        return self.view