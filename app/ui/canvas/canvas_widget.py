from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout
)

from app.ui.canvas.graphics_scene import (
    GraphicsScene
)

from app.ui.canvas.graphics_view import (
    GraphicsView
)

from app.ui.canvas.node_factory import (
    NodeFactory
)

from app.ui.canvas.node_item import (
    NodeItem
)

from app.ui.canvas.wire_item import (
    WireItem
)


class CanvasWidget(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.module_manager = None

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

        self.setLayout(
            layout
        )

    # -----------------------------------------------------

    def set_module_manager(self, manager):

        self.module_manager = manager

    # -----------------------------------------------------

    def drop_module(self, module_name, x, y):

        if self.module_manager is None:
            return

        module = self.module_manager.get_module(
            module_name
        )

        if module is None:
            return

        node = NodeFactory.create_from_module(
            module
        )

        node.setPos(
            x,
            y
        )

        self.scene.addItem(
            node
        )

    # -----------------------------------------------------

    def add_node(self, title, x, y):

        node = NodeItem(title)

        node.setPos(
            x,
            y
        )

        self.scene.addItem(
            node
        )

        return node

    # -----------------------------------------------------

    def add_module_node(self, module, x, y):

        node = NodeFactory.create_from_module(
            module
        )

        node.setPos(
            x,
            y
        )

        self.scene.addItem(
            node
        )

        return node

    # -----------------------------------------------------

    def add_wire(self, start, end):

        wire = WireItem(
            start,
            end
        )

        self.scene.addItem(
            wire
        )

        return wire

    # -----------------------------------------------------

    def clear_canvas(self):

        self.scene.clear()