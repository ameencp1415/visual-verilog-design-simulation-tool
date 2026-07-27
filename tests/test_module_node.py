import sys

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow
)

from app.core.managers.module_manager import (
    ModuleManager
)

from app.ui.canvas.canvas_widget import (
    CanvasWidget
)


def main():

    app = QApplication(
        sys.argv
    )

    manager = ModuleManager()

    module = manager.import_module(
        "examples/modules/adder.v"
    )

    window = QMainWindow()

    canvas = CanvasWidget()

    canvas.add_module_node(
        module,
        100,
        100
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