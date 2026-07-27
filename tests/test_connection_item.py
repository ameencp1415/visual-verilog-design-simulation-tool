"""
Interactive connection test.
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


def build_adder():

    node = NodeModel(
        "Adder",
        100,
        200,
    )

    node.add_port(
        PortModel(
            "a",
            PortDirection.INPUT,
        )
    )

    node.add_port(
        PortModel(
            "b",
            PortDirection.INPUT,
        )
    )

    node.add_port(
        PortModel(
            "sum",
            PortDirection.OUTPUT,
        )
    )

    return node


def build_register():

    node = NodeModel(
        "Register",
        500,
        200,
    )

    node.add_port(
        PortModel(
            "D",
            PortDirection.INPUT,
        )
    )

    node.add_port(
        PortModel(
            "Q",
            PortDirection.OUTPUT,
        )
    )

    return node


def main():

    app = QApplication(sys.argv)

    scene = GraphicsScene()

    adder_item = NodeItem(build_adder())
    register_item = NodeItem(build_register())

    scene.addItem(adder_item)
    scene.addItem(register_item)

    view = GraphicsView(scene)

    view.resize(1200, 700)

    view.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()