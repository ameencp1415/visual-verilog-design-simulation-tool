"""
application.py

Creates and manages the lifetime of the Visual Verilog Tool application.
"""

import sys

from PySide6.QtGui import QUndoStack
from PySide6.QtWidgets import QApplication

from app.graph.clipboard import ClipboardManager
from app.ui.main_window import MainWindow


class Application:

    def __init__(self):

        self.qt_app = QApplication(sys.argv)

        self.qt_app.setApplicationName("Visual Verilog Tool")
        self.qt_app.setApplicationVersion("1.0.0")
        self.qt_app.setOrganizationName("Visual Verilog")

        self.undo_stack = QUndoStack()

        self.clipboard = ClipboardManager()

        self.main_window = MainWindow(
            self.undo_stack,
            self.clipboard,
        )

    def run(self):

        self.main_window.show()

        return self.qt_app.exec()