from PySide6.QtCore import QPointF
from PySide6.QtGui import QPainterPath, QPen, QColor
from PySide6.QtWidgets import QGraphicsPathItem


class WireItem(QGraphicsPathItem):
    """
    Represents a wire connecting two PortItems.
    """

    def __init__(self, start_port=None, end_port=None):
        super().__init__()

        self.start_port = start_port
        self.end_port = end_port

        self.temp_end = QPointF()

        self.setPen(QPen(QColor(40, 40, 40), 2))

        if self.start_port:
            self.start_port.add_wire(self)

        if self.end_port:
            self.end_port.add_wire(self)

        self.update_path()

    # ---------------------------------------------------------

    def set_temp_end(self, point):
        """
        Used while the user is dragging a wire.
        """
        self.temp_end = point
        self.update_path()

    # ---------------------------------------------------------

    def set_end_port(self, port):
        """
        Converts a temporary wire into a permanent wire.
        """
        self.end_port = port

        if port:
            port.add_wire(self)

        self.update_path()

    # ---------------------------------------------------------

    def update_path(self):
        """
        Recalculate the Bezier curve.
        """

        if self.start_port is None:
            return

        p1 = self.start_port.connection_point()

        if self.end_port is not None:
            p2 = self.end_port.connection_point()
        else:
            p2 = self.temp_end

        dx = abs(p2.x() - p1.x())

        control1 = QPointF(
            p1.x() + dx * 0.5,
            p1.y()
        )

        control2 = QPointF(
            p2.x() - dx * 0.5,
            p2.y()
        )

        path = QPainterPath()

        path.moveTo(p1)

        path.cubicTo(
            control1,
            control2,
            p2
        )

        self.setPath(path)

    # ---------------------------------------------------------

    def remove(self):
        """
        Disconnects this wire from both ports.
        """

        if self.start_port:
            self.start_port.remove_wire(self)

        if self.end_port:
            self.end_port.remove_wire(self)