from PySide6.QtCore import Qt, QMimeData
from PySide6.QtGui import QDrag
from PySide6.QtWidgets import QListWidget


class ModuleListWidget(QListWidget):
    """
    Custom list widget used by the Module Library.

    Responsible only for starting drag operations.
    """

    MIME_TYPE = "application/x-verilog-module"

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setDragEnabled(True)

        self.setSelectionMode(
            QListWidget.SingleSelection
        )

    # ---------------------------------------------------------

    def startDrag(self, supportedActions):

        item = self.currentItem()

        if item is None:
            return

        module = item.data(Qt.UserRole)

        if module is None:
            return

        mime = QMimeData()

        mime.setData(
            self.MIME_TYPE,
            module.name.encode()
        )

        drag = QDrag(self)

        drag.setMimeData(
            mime
        )

        drag.exec(
            Qt.CopyAction
        )