"""
menu_bar.py

Application menu bar.
"""

from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QMenuBar


class AppMenuBar(QMenuBar):

    def __init__(
        self,
        parent=None
    ):

        super().__init__(parent)

        self._create_actions()

        self._create_menus()


    def _create_actions(self):

        # -------------------------------------------------
        # File
        # -------------------------------------------------

        self.new_project_action = QAction(
            "New Project",
            self
        )

        self.new_project_action.setShortcut(
            QKeySequence.New
        )


        self.open_project_action = QAction(
            "Open Project",
            self
        )

        self.open_project_action.setShortcut(
            QKeySequence.Open
        )


        self.save_action = QAction(
            "Save",
            self
        )

        self.save_action.setShortcut(
            QKeySequence.Save
        )


        self.exit_action = QAction(
            "Exit",
            self
        )

        self.exit_action.setShortcut(
            QKeySequence.Quit
        )


        # -------------------------------------------------
        # Edit
        # -------------------------------------------------

        self.undo_action = QAction(
            "Undo",
            self
        )

        self.undo_action.setShortcut(
            QKeySequence.Undo
        )


        self.redo_action = QAction(
            "Redo",
            self
        )

        self.redo_action.setShortcut(
            QKeySequence.Redo
        )


        self.cut_action = QAction(
            "Cut",
            self
        )

        self.cut_action.setShortcut(
            QKeySequence.Cut
        )


        self.copy_action = QAction(
            "Copy",
            self
        )

        self.copy_action.setShortcut(
            QKeySequence.Copy
        )


        self.paste_action = QAction(
            "Paste",
            self
        )

        self.paste_action.setShortcut(
            QKeySequence.Paste
        )


        self.duplicate_action = QAction(
            "Duplicate",
            self
        )

        self.duplicate_action.setShortcut(
            "Ctrl+D"
        )


        self.delete_action = QAction(
            "Delete",
            self
        )

        self.delete_action.setShortcut(
            QKeySequence.Delete
        )


        # -------------------------------------------------
        # Insert
        # -------------------------------------------------

        self.add_node_action = QAction(
            "Add Node",
            self
        )


        # -------------------------------------------------
        # Simulation
        # -------------------------------------------------

        self.run_simulation_action = QAction(
            "Run Simulation",
            self
        )

        self.run_simulation_action.setShortcut(
            "F5"
        )


        # -------------------------------------------------
        # View
        # -------------------------------------------------

        self.zoom_in_action = QAction(
            "Zoom In",
            self
        )

        self.zoom_in_action.setShortcut(
            QKeySequence.ZoomIn
        )


        self.zoom_out_action = QAction(
            "Zoom Out",
            self
        )

        self.zoom_out_action.setShortcut(
            QKeySequence.ZoomOut
        )


        self.reset_zoom_action = QAction(
            "Reset Zoom",
            self
        )

        self.reset_zoom_action.setShortcut(
            "Ctrl+0"
        )


    # --------------------------------------------------

    def _create_menus(self):

        # File

        file_menu = self.addMenu(
            "&File"
        )

        file_menu.addAction(
            self.new_project_action
        )

        file_menu.addAction(
            self.open_project_action
        )

        file_menu.addAction(
            self.save_action
        )

        file_menu.addSeparator()

        file_menu.addAction(
            self.exit_action
        )


        # Edit

        edit_menu = self.addMenu(
            "&Edit"
        )

        edit_menu.addAction(
            self.undo_action
        )

        edit_menu.addAction(
            self.redo_action
        )

        edit_menu.addSeparator()

        edit_menu.addAction(
            self.cut_action
        )

        edit_menu.addAction(
            self.copy_action
        )

        edit_menu.addAction(
            self.paste_action
        )

        edit_menu.addAction(
            self.duplicate_action
        )

        edit_menu.addSeparator()

        edit_menu.addAction(
            self.delete_action
        )


        # Insert

        insert_menu = self.addMenu(
            "&Insert"
        )

        insert_menu.addAction(
            self.add_node_action
        )


        # Simulation

        simulation_menu = self.addMenu(
            "&Simulation"
        )

        simulation_menu.addAction(
            self.run_simulation_action
        )


        # View

        view_menu = self.addMenu(
            "&View"
        )

        view_menu.addAction(
            self.zoom_in_action
        )

        view_menu.addAction(
            self.zoom_out_action
        )

        view_menu.addAction(
            self.reset_zoom_action
        )