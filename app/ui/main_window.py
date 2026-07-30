"""
main_window.py

Main application window.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QMessageBox,
)

from app.ui.canvas_widget import CanvasWidget
from app.ui.library.module_library import ModuleLibrary
from app.ui.menu_bar import AppMenuBar
from app.ui.status_bar import AppStatusBar
from app.ui.tool_bar import AppToolBar

from app.simulation.simulation_runner import (
    SimulationRunner,
)


class MainWindow(QMainWindow):

    def __init__(
        self,
        undo_stack,
        clipboard,
    ):

        super().__init__()

        self.undo_stack = undo_stack

        self.clipboard = clipboard

        self.simulator = SimulationRunner()

        self._create_window()

        self._create_widgets()

        self._setup_layout()

        self._connect_signals()


    # --------------------------------------------------
    # Window
    # --------------------------------------------------

    def _create_window(self):

        self.setWindowTitle(
            "Visual Verilog Tool"
        )

        self.resize(
            1400,
            900
        )

        self.setMinimumSize(
            1000,
            700
        )


    # --------------------------------------------------
    # Widgets
    # --------------------------------------------------

    def _create_widgets(self):

        self.menu = AppMenuBar(
            self
        )

        self.toolbar = AppToolBar(
            self
        )

        self.status = AppStatusBar(
            self
        )

        self.canvas = CanvasWidget(
            self.undo_stack,
            self.clipboard,
            self,
        )

        self.module_library = ModuleLibrary(
            self
        )


    # --------------------------------------------------
    # Layout
    # --------------------------------------------------

    def _setup_layout(self):

        self.setMenuBar(
            self.menu
        )

        self.addToolBar(
            Qt.TopToolBarArea,
            self.toolbar,
        )

        self.setCentralWidget(
            self.canvas
        )

        self.setStatusBar(
            self.status
        )

        self.addDockWidget(
            Qt.LeftDockWidgetArea,
            self.module_library,
        )


    # --------------------------------------------------
    # Simulation
    # --------------------------------------------------

    def run_simulation(self):

        try:

            graph = (
                self.canvas
                .scene
                .graph_model
            )


            result = self.simulator.run(
                graph
            )


            if result.returncode == 0:

                QMessageBox.information(
                    self,
                    "Simulation Complete",
                    "Simulation finished successfully.\n\nwave.vcd generated.",
                )

            else:

                QMessageBox.critical(
                    self,
                    "Simulation Failed",
                    result.stderr,
                )


        except Exception as error:

            QMessageBox.critical(
                self,
                "Simulation Error",
                str(error),
            )


    # --------------------------------------------------
    # Signals
    # --------------------------------------------------

    def _connect_signals(self):

        # ---------------- File ----------------

        self.menu.exit_action.triggered.connect(
            self.close
        )


        # ---------------- Insert ----------------

        self.menu.add_node_action.triggered.connect(
            self.canvas.add_node
        )


        # ---------------- Edit ----------------

        self.menu.copy_action.triggered.connect(
            self.canvas.copy_selected
        )


        self.menu.cut_action.triggered.connect(
            self.canvas.cut_selected
        )


        self.menu.paste_action.triggered.connect(
            self.canvas.paste
        )


        self.menu.duplicate_action.triggered.connect(
            self.canvas.duplicate_selected
        )


        self.menu.delete_action.triggered.connect(
            self.canvas.delete_selected
        )


        # ---------------- Undo / Redo ----------------

        self.menu.undo_action.triggered.connect(
            self.undo_stack.undo
        )


        self.menu.redo_action.triggered.connect(
            self.undo_stack.redo
        )


        # ---------------- Simulation ----------------

        self.menu.run_simulation_action.triggered.connect(
            self.run_simulation
        )