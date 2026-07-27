"""
tool_bar.py

Application toolbar.
"""

from PySide6.QtWidgets import QToolBar


class AppToolBar(QToolBar):

    def __init__(self, parent=None):
        super().__init__("Main Toolbar", parent)

        self.setMovable(False)
        self.setFloatable(False)

        self._create_toolbar()

    def _create_toolbar(self):

        menu = self.parent().menu

        # File

        self.addAction(menu.new_project_action)
        self.addAction(menu.open_project_action)
        self.addAction(menu.save_action)

        self.addSeparator()

        # Graph

        self.addAction(menu.add_node_action)

        self.addSeparator()

        # Edit

        self.addAction(menu.undo_action)
        self.addAction(menu.redo_action)

        self.addSeparator()

        self.addAction(menu.cut_action)
        self.addAction(menu.copy_action)
        self.addAction(menu.paste_action)
        self.addAction(menu.delete_action)

        self.addSeparator()

        # View

        self.addAction(menu.zoom_in_action)
        self.addAction(menu.zoom_out_action)
        self.addAction(menu.reset_zoom_action)