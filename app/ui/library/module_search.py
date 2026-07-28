"""
module_search.py

Search box for the module library.
"""

from PySide6.QtCore import Signal
from PySide6.QtWidgets import QLineEdit


class ModuleSearch(QLineEdit):
    """
    Search box used to filter the module library.
    """

    search_changed = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self._configure()

        self.textChanged.connect(self.search_changed.emit)

    # --------------------------------------------------
    # UI
    # --------------------------------------------------

    def _configure(self):

        self.setPlaceholderText("Search modules...")

        self.setClearButtonEnabled(True)

        self.setMinimumHeight(30)