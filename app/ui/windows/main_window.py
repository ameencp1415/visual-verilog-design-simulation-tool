from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QFileDialog,
    QDockWidget,
    QMainWindow,
    QMessageBox,
    QStatusBar,
    QToolBar,
)

from app.ui.canvas.canvas_widget import CanvasWidget
from app.ui.module_library.module_library_widget import ModuleLibraryWidget


class MainWindow(QMainWindow):

    def __init__(self, app_context):

        super().__init__()

        self.app_context = app_context

        self.setWindowTitle(
            "Visual Verilog Design and Simulation Tool"
        )

        self.resize(
            1400,
            900
        )

        self._create_central_widget()

        self._create_module_library()

        self._create_menu_bar()

        self._create_toolbar()

        self._create_status_bar()

    # -------------------------------------------------

    def _create_central_widget(self):

        self.canvas = CanvasWidget()

        self.canvas.set_module_manager(

            self.app_context.module_manager

        )

        self.setCentralWidget(

            self.canvas

        )

    # -------------------------------------------------

    def _create_module_library(self):

        self.module_library = ModuleLibraryWidget()

        dock = QDockWidget(

            "Module Library",

            self

        )

        dock.setWidget(

            self.module_library

        )

        dock.setAllowedAreas(

            Qt.LeftDockWidgetArea
            |
            Qt.RightDockWidgetArea

        )

        self.addDockWidget(

            Qt.LeftDockWidgetArea,

            dock

        )

    # -------------------------------------------------

    def _create_menu_bar(self):

        menu = self.menuBar()

        file_menu = menu.addMenu("File")

        menu.addMenu("Edit")

        menu.addMenu("View")

        help_menu = menu.addMenu("Help")

        self.import_action = QAction(

            "Import Verilog...",

            self

        )

        self.exit_action = QAction(

            "Exit",

            self

        )

        file_menu.addAction(

            self.import_action

        )

        file_menu.addSeparator()

        file_menu.addAction(

            self.exit_action

        )

        self.import_action.triggered.connect(

            self.import_verilog

        )

        self.exit_action.triggered.connect(

            self.close

        )

        about = QAction(

            "About",

            self

        )

        help_menu.addAction(

            about

        )

        about.triggered.connect(

            self.show_about

        )

    # -------------------------------------------------

    def _create_toolbar(self):

        toolbar = QToolBar()

        self.addToolBar(

            toolbar

        )

        toolbar.addAction(

            self.import_action

        )

    # -------------------------------------------------

    def _create_status_bar(self):

        self.setStatusBar(

            QStatusBar()

        )

        self.statusBar().showMessage(

            "Ready"

        )

    # -------------------------------------------------

    def import_verilog(self):

        filename, _ = QFileDialog.getOpenFileName(

            self,

            "Import Verilog",

            "",

            "Verilog Files (*.v)"

        )

        if not filename:

            return

        try:

            module = (

                self.app_context

                .import_service

                .import_verilog(

                    filename

                )

            )

            self.module_library.refresh(

                self.app_context

                .module_manager

                .get_all_modules()

            )

            self.statusBar().showMessage(

                f"Imported {module.name}",

                3000

            )

        except Exception as e:

            QMessageBox.critical(

                self,

                "Import Error",

                str(e)

            )

    # -------------------------------------------------

    def show_about(self):

        QMessageBox.about(

            self,

            "About",

            "Visual Verilog Design and Simulation Tool"

        )