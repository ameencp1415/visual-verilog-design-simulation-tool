"""
menu_bar.py

Application menu bar.
"""

from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMenuBar


class AppMenuBar(QMenuBar):

    def __init__(self, parent=None):
        super().__init__(parent)

        self._create_actions()
        self._create_menus()

    def _create_actions(self):

        # ----------------------------
        # File
        # ----------------------------

        self.new_project_action = QAction("New Project", self)
        self.open_project_action = QAction("Open Project...", self)
        self.save_action = QAction("Save", self)
        self.save_as_action = QAction("Save As...", self)
        self.exit_action = QAction("Exit", self)

        # ----------------------------
        # Graph
        # ----------------------------

        self.add_node_action = QAction("Add Node", self)

        # ----------------------------
        # Edit
        # ----------------------------

        self.undo_action = QAction("Undo", self)
        self.redo_action = QAction("Redo", self)

        self.cut_action = QAction("Cut", self)
        self.copy_action = QAction("Copy", self)
        self.paste_action = QAction("Paste", self)
        self.delete_action = QAction("Delete", self)

        # ----------------------------
        # View
        # ----------------------------

        self.zoom_in_action = QAction("Zoom In", self)
        self.zoom_out_action = QAction("Zoom Out", self)
        self.reset_zoom_action = QAction("Reset Zoom", self)

        # ----------------------------
        # Help
        # ----------------------------

        self.about_action = QAction("About", self)

    def _create_menus(self):

        # ----------------------------
        # File
        # ----------------------------

        file_menu = self.addMenu("File")

        file_menu.addAction(self.new_project_action)
        file_menu.addAction(self.open_project_action)

        file_menu.addSeparator()

        file_menu.addAction(self.save_action)
        file_menu.addAction(self.save_as_action)

        file_menu.addSeparator()

        file_menu.addAction(self.exit_action)

        # ----------------------------
        # Graph
        # ----------------------------

        graph_menu = self.addMenu("Graph")

        graph_menu.addAction(self.add_node_action)

        # ----------------------------
        # Edit
        # ----------------------------

        edit_menu = self.addMenu("Edit")

        edit_menu.addAction(self.undo_action)
        edit_menu.addAction(self.redo_action)

        edit_menu.addSeparator()

        edit_menu.addAction(self.cut_action)
        edit_menu.addAction(self.copy_action)
        edit_menu.addAction(self.paste_action)

        edit_menu.addSeparator()

        edit_menu.addAction(self.delete_action)

        # ----------------------------
        # View
        # ----------------------------

        view_menu = self.addMenu("View")

        view_menu.addAction(self.zoom_in_action)
        view_menu.addAction(self.zoom_out_action)

        view_menu.addSeparator()

        view_menu.addAction(self.reset_zoom_action)

        # ----------------------------
        # Help
        # ----------------------------

        help_menu = self.addMenu("Help")

        help_menu.addAction(self.about_action)