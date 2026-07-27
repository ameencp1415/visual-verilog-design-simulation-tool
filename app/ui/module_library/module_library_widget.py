from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QListWidgetItem,
    QVBoxLayout,
    QWidget,
)

from app.ui.module_library.module_list_widget import (
    ModuleListWidget
)


class ModuleLibraryWidget(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.list_widget = ModuleListWidget()

        layout = QVBoxLayout()

        layout.setContentsMargins(
            5,
            5,
            5,
            5
        )

        layout.addWidget(
            self.list_widget
        )

        self.setLayout(
            layout
        )

    # ---------------------------------------------------------

    def add_module(self, module):

        item = QListWidgetItem(
            module.name
        )

        item.setData(
            Qt.UserRole,
            module
        )

        self.list_widget.addItem(
            item
        )

    # ---------------------------------------------------------

    def refresh(self, modules):

        self.list_widget.clear()

        for module in sorted(
            modules,
            key=lambda m: m.name.lower()
        ):

            self.add_module(
                module
            )

    # ---------------------------------------------------------

    def clear(self):

        self.list_widget.clear()

    # ---------------------------------------------------------

    def selected_module(self):

        item = self.list_widget.currentItem()

        if item is None:
            return None

        return item.data(
            Qt.UserRole
        )

    # ---------------------------------------------------------

    def module_names(self):

        names = []

        for index in range(
            self.list_widget.count()
        ):

            names.append(
                self.list_widget.item(index).text()
            )

        return names