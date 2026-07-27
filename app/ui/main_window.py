"""
main_window.py

Main application window.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow

from app.ui.menu_bar import AppMenuBar
from app.ui.tool_bar import AppToolBar
from app.ui.status_bar import AppStatusBar
from app.ui.canvas_widget import CanvasWidget


class MainWindow(QMainWindow):

    def __init__(self, undo_stack):
        super().__init__()

        self.undo_stack = undo_stack

        self._create_window()
        self._create_widgets()
        self._setup_layout()
        self._connect_signals()

    def _create_window(self):

        self.setWindowTitle("Visual Verilog Tool")
        self.resize(1400, 900)
        self.setMinimumSize(1000, 700)

    def _create_widgets(self):

        self.menu = AppMenuBar(self)

        self.toolbar = AppToolBar(self)

        self.status = AppStatusBar(self)

        self.canvas = CanvasWidget(self.undo_stack, self)

    def _setup_layout(self):

        self.setMenuBar(self.menu)
        self.addToolBar(Qt.TopToolBarArea, self.toolbar)
        self.setCentralWidget(self.canvas)
        self.setStatusBar(self.status)

    def _connect_signals(self):

        self.menu.add_node_action.triggered.connect(
            self.canvas.add_node
        )

        self.menu.delete_action.triggered.connect(
            self.canvas.delete_selected
        )

        self.menu.undo_action.triggered.connect(
            self.undo_stack.undo
        )

        self.menu.redo_action.triggered.connect(
            self.undo_stack.redo
        )

        self.menu.exit_action.triggered.connect(
            self.close
        )