"""
module_tree.py
"""

from collections import defaultdict
import json

from PySide6.QtCore import Qt, QMimeData
from PySide6.QtGui import QDrag
from PySide6.QtWidgets import QTreeWidget, QTreeWidgetItem


class ModuleTree(QTreeWidget):
    """
    Tree widget displaying HDL modules.
    """

    MIME_TYPE = "application/x-verilog-module"

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setHeaderHidden(True)
        self.setAnimated(True)
        self.setDragEnabled(True)

        self._repository = None

    # --------------------------------------------------

    def set_repository(self, repository):
        self._repository = repository
        self.populate()

    # --------------------------------------------------

    def populate(self):

        self.clear()

        if self._repository is None:
            return

        categories = defaultdict(list)

        for module in self._repository:
            categories[module.category].append(module)

        for category_name in sorted(categories.keys()):

            category = QTreeWidgetItem(self)
            category.setText(0, category_name)
            category.setExpanded(True)

            for module in sorted(
                categories[category_name],
                key=lambda m: m.name.lower(),
            ):

                item = QTreeWidgetItem(category)
                item.setText(0, module.name)
                item.setData(
                    0,
                    Qt.UserRole,
                    module,
                )

    # --------------------------------------------------
    # Drag Support
    # --------------------------------------------------

    def startDrag(self, supportedActions):

        item = self.currentItem()

        if item is None:
            return

        module = item.data(0, Qt.UserRole)

        if module is None:
            return

        mime = QMimeData()

        payload = {
            "name": module.name,
            "category": module.category,
        }

        mime.setData(
            self.MIME_TYPE,
            json.dumps(payload).encode(),
        )

        drag = QDrag(self)
        drag.setMimeData(mime)

        drag.exec(Qt.CopyAction)

    # --------------------------------------------------

    def filter_modules(self, text):

        text = text.lower().strip()

        root = self.invisibleRootItem()

        for i in range(root.childCount()):

            category = root.child(i)

            visible = 0

            for j in range(category.childCount()):

                child = category.child(j)

                match = text in child.text(0).lower()

                child.setHidden(not match)

                if match:
                    visible += 1

            category.setHidden(visible == 0)

            if visible:
                category.setExpanded(True)

    # --------------------------------------------------

    def selected_module(self):

        item = self.currentItem()

        if item is None:
            return None

        return item.data(0, Qt.UserRole)