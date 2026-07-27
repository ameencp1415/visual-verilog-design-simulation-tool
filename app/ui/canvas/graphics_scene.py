from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGraphicsScene

from app.ui.canvas.port_item import PortItem
from app.ui.canvas.wire_item import WireItem


class GraphicsScene(QGraphicsScene):

    def __init__(self, parent=None):
        super().__init__(parent)

        self.active_port = None
        self.temp_wire = None

    # -----------------------------------------------------

    def mousePressEvent(self, event):

        item = self.itemAt(event.scenePos(), self.views()[0].transform())

        if isinstance(item, PortItem):

            self.active_port = item

            self.temp_wire = WireItem(start_port=item)

            self.addItem(self.temp_wire)

            self.temp_wire.set_temp_end(event.scenePos())

            event.accept()
            return

        super().mousePressEvent(event)

    # -----------------------------------------------------

    def mouseMoveEvent(self, event):

        if self.temp_wire:

            self.temp_wire.set_temp_end(event.scenePos())

            event.accept()
            return

        super().mouseMoveEvent(event)

    # -----------------------------------------------------

    def mouseReleaseEvent(self, event):

        if self.temp_wire is None:

            super().mouseReleaseEvent(event)
            return

        item = self.itemAt(event.scenePos(), self.views()[0].transform())

        if (
            isinstance(item, PortItem)
            and item is not self.active_port
            and self.is_valid_connection(
                self.active_port,
                item
            )
        ):

            self.temp_wire.set_end_port(item)

        else:

            self.removeItem(self.temp_wire)

        self.temp_wire = None
        self.active_port = None

        event.accept()

    # -----------------------------------------------------

    def is_valid_connection(self, port1, port2):

        if port1.direction == port2.direction:
            return False

        if port1.parentItem() == port2.parentItem():
            return False

        return True