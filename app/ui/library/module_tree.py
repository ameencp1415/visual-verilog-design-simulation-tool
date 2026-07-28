"""
module_tree.py
"""

from collections import defaultdict

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QTreeWidget, QTreeWidgetItem


class ModuleTree(QTreeWidget):
    """
    Tree widget that displays modules from a ModuleRepository.
    """

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setHeaderHidden(True)
        self.setAnimated(True)
        self.setDragEnabled(True)

        self._repository = None

    # --------------------------------------------------

    def set_repository(self, repository):
        """
        Assign the module repository and rebuild the tree.
        """
        self._repository = repository
        self.populate()

    # --------------------------------------------------

    def populate(self):
        """
        Populate the tree from the repository.
        """

        self.clear()

        if self._repository is None:
            return

        categories = defaultdict(list)

        for module in self._repository:
            categories[module.category].append(module)

        for category_name in sorted(categories.keys()):

            category_item = QTreeWidgetItem(self)
            category_item.setText(0, category_name)
            category_item.setExpanded(True)

            modules = sorted(
                categories[category_name],
                key=lambda m: m.name.lower()
            )

            for module in modules:

                item = QTreeWidgetItem(category_item)

                item.setText(0, module.name)

                item.setData(
                    0,
                    Qt.UserRole,
                    module,
                )

    # --------------------------------------------------

    def filter_modules(self, text):

        text = text.lower().strip()

        root = self.invisibleRootItem()

        for i in range(root.childCount()):

            category = root.child(i)

            visible_children = 0

            for j in range(category.childCount()):

                child = category.child(j)

                match = text in child.text(0).lower()

                child.setHidden(not match)

                if match:
                    visible_children += 1

            category.setHidden(visible_children == 0)

            if visible_children:
                category.setExpanded(True)

    # --------------------------------------------------

    def selected_module(self):

        item = self.currentItem()

        if item is None:
            return None

        return item.data(0, Qt.UserRole)