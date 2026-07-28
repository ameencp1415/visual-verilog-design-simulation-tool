"""
module_item.py

Defines the ModuleItem class used by the module library.
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QTreeWidgetItem

from app.hdl.models.module_model import ModuleModel


class ModuleItem(QTreeWidgetItem):
    """
    Tree item representing a single HDL module.
    """

    def __init__(self, module: ModuleModel):
        super().__init__()

        self.module = module

        self.setText(0, module.name)

        self.setData(
            0,
            Qt.UserRole,
            module.name,
        )

    def module_model(self) -> ModuleModel:
        """
        Return the associated HDL module.
        """

        return self.module