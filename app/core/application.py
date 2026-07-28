"""
application.py

Creates and manages the lifetime of the Visual Verilog Tool application.
"""

import sys

from PySide6.QtGui import QUndoStack
from PySide6.QtWidgets import QApplication

from app.graph.clipboard import ClipboardManager
from app.hdl.repository.module_repository import ModuleRepository
from app.hdl.repository.builtin_modules import load_builtin_modules
from app.ui.main_window import MainWindow


class Application:
    """
    Main application controller.
    Responsible for creating all shared application-wide objects.
    """

    def __init__(self):

        # --------------------------------------------------
        # Qt Application
        # --------------------------------------------------

        self.qt_app = QApplication(sys.argv)

        self.qt_app.setApplicationName("Visual Verilog Tool")
        self.qt_app.setApplicationVersion("1.0.0")
        self.qt_app.setOrganizationName("Visual Verilog")

        # --------------------------------------------------
        # Shared Managers
        # --------------------------------------------------

        self.undo_stack = QUndoStack()
        self.clipboard = ClipboardManager()

        # --------------------------------------------------
        # HDL Repository
        # --------------------------------------------------

        self.module_repository = ModuleRepository()
        load_builtin_modules(self.module_repository)

        # --------------------------------------------------
        # Main Window
        # --------------------------------------------------

        self.main_window = MainWindow(
            self.undo_stack,
            self.clipboard,
        )

        # --------------------------------------------------
        # Inject Shared Repository
        # --------------------------------------------------

        self.main_window.module_library.set_repository(
            self.module_repository
        )

        self.main_window.canvas.set_repository(
            self.module_repository
        )

    # ------------------------------------------------------

    def run(self):

        self.main_window.show()

        return self.qt_app.exec()