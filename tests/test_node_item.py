"""
Test for NodeItem.
"""

import sys

from PySide6.QtWidgets import QApplication

from app.graph.models import (
    NodeModel,
    PortDirection,
    PortModel,
)
from app.graph.nodes import NodeItem
from app.graph.scene import GraphicsScene
from app.graph.view import GraphicsView


def main():

    app = QApplication(sys.argv)

    scene = GraphicsScene()

    node = NodeModel(
        name="Adder",
        x=100,
        y=100,
    )

    node.add_port(
        PortModel(
            name="a",
            direction=PortDirection.INPUT,
        )
    )

    node.add_port(
        PortModel(
            name="b",
            direction=PortDirection.INPUT,
        )
    )

    node.add_port(
        PortModel(
            name="sum",
            direction=PortDirection.OUTPUT,
        )
    )

    node.add_port(
        PortModel(
            name="cout",
            direction=PortDirection.OUTPUT,
        )
    )

    node_item = NodeItem(node)

    scene.addItem(node_item)

    view = GraphicsView(scene)
    view.resize(1200, 800)
    view.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()