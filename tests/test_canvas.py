import sys

from PySide6.QtCore import QPointF

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow
)

from app.ui.canvas.canvas_widget import (
    CanvasWidget
)


def main():

    app = QApplication(
        sys.argv
    )

    window = QMainWindow()

    canvas = CanvasWidget()

    node1 = canvas.add_node(
        "adder",
        100,
        100
    )

    node1.add_input_port("a")
    node1.add_input_port("b")
    node1.add_output_port("sum")

    node2 = canvas.add_node(
        "adder",
        500,
        250
    )

    node2.add_input_port("a")
    node2.add_input_port("b")
    node2.add_output_port("sum")

    canvas.add_wire(
        QPointF(
            320,
            150
        ),
        QPointF(
            500,
            300
        )
    )

    window.setCentralWidget(
        canvas
    )

    window.resize(
        1200,
        800
    )

    window.show()

    sys.exit(
        app.exec()
    )


if __name__ == "__main__":
    main()