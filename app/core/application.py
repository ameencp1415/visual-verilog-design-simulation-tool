"""
application.py

Creates and manages the lifetime of the Visual Verilog Tool application.
"""

import sys

from PySide6.QtGui import QUndoStack
from PySide6.QtWidgets import QApplication

from app.ui.main_window import MainWindow


class Application:
    """
    Main application controller.
    """

    def __init__(self):

        self.qt_app = QApplication(sys.argv)

        self.qt_app.setApplicationName("Visual Verilog Tool")
        self.qt_app.setApplicationVersion("1.0.0")
        self.qt_app.setOrganizationName("Visual Verilog")

        # Global undo stack
        self.undo_stack = QUndoStack()

        self.main_window = MainWindow(self.undo_stack)

    def run(self):

        self.main_window.show()

        return self.qt_app.exec()