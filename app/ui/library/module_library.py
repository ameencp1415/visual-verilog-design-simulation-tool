"""
module_library.py

Dock widget containing the module search bar and module tree.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QDockWidget,
    QWidget,
    QVBoxLayout,
)

from app.ui.library.module_search import ModuleSearch
from app.ui.library.module_tree import ModuleTree


class ModuleLibrary(QDockWidget):
    def __init__(self, parent=None):
        super().__init__("Module Library", parent)

        self.setObjectName("ModuleLibraryDock")

        self.setAllowedAreas(
            Qt.LeftDockWidgetArea |
            Qt.RightDockWidgetArea
        )

        container = QWidget(self)

        layout = QVBoxLayout(container)
        layout.setContentsMargins(6, 6, 6, 6)
        layout.setSpacing(6)

        self.search = ModuleSearch()
        self.tree = ModuleTree()

        layout.addWidget(self.search)
        layout.addWidget(self.tree)

        self.setWidget(container)

        self._repository = None

        self._connect_signals()

    # --------------------------------------------------
    # Repository
    # --------------------------------------------------

    def set_repository(self, repository):
        """
        Assign the module repository to the tree.
        """
        self._repository = repository
        self.tree.set_repository(repository)

    def repository(self):
        return self._repository

    # --------------------------------------------------
    # Signal Connections
    # --------------------------------------------------

    def _connect_signals(self):
        self.search.search_changed.connect(
            self.tree.filter_modules
        )

    # --------------------------------------------------
    # Accessors
    # --------------------------------------------------

    def search_widget(self):
        return self.search

    def tree_widget(self):
        return self.tree