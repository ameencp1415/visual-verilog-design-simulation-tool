"""
Test for PortItem.
"""

import sys

from PySide6.QtWidgets import QApplication

from app.graph.models import PortDirection, PortModel
from app.graph.ports import PortItem
from app.graph.scene import GraphicsScene
from app.graph.view import GraphicsView


def main():
    app = QApplication(sys.argv)

    scene = GraphicsScene()

    input_port = PortItem(
        PortModel(name="a", direction=PortDirection.INPUT)
    )
    input_port.setPos(200, 200)

    output_port = PortItem(
        PortModel(name="sum", direction=PortDirection.OUTPUT)
    )
    output_port.setPos(300, 200)

    scene.addItem(input_port)
    scene.addItem(output_port)

    view = GraphicsView(scene)
    view.resize(800, 600)
    view.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()