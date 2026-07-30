from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QColor, QPen
from PySide6.QtWidgets import QGraphicsEllipseItem


class PortItem(QGraphicsEllipseItem):
    """
    Visual port.

    Connected to a backend Graph PortModel.
    """

    RADIUS = 5

    def __init__(
        self,
        name,
        direction,
        node_id=None,
        parent=None
    ):

        super().__init__(
            -self.RADIUS,
            -self.RADIUS,
            self.RADIUS * 2,
            self.RADIUS * 2,
            parent
        )

        # -------------------------
        # GUI Information
        # -------------------------

        self.name = name

        self.direction = direction

        self.node_id = node_id

        self.port_id = (
            f"{node_id}:{name}"
        )

        # -------------------------
        # Backend Graph Port
        # -------------------------

        self.graph_port = None

        # -------------------------

        self.connected_wires = []

        self.setBrush(
            QBrush(
                QColor(
                    80,
                    180,
                    255
                )
            )
        )

        self.setPen(
            QPen(
                Qt.black,
                1
            )
        )

        self.setAcceptHoverEvents(True)

    # --------------------------------------------------

    def connection_point(self):

        return self.mapToScene(
            self.boundingRect().center()
        )

    # --------------------------------------------------

    def add_wire(
        self,
        wire
    ):

        if wire not in self.connected_wires:

            self.connected_wires.append(
                wire
            )

    # --------------------------------------------------

    def remove_wire(
        self,
        wire
    ):

        if wire in self.connected_wires:

            self.connected_wires.remove(
                wire
            )

    # --------------------------------------------------

    def update_connected_wires(self):

        for wire in self.connected_wires:

            wire.update_path()

    # --------------------------------------------------

    def hoverEnterEvent(
        self,
        event
    ):

        self.setScale(
            1.3
        )

        super().hoverEnterEvent(
            event
        )

    # --------------------------------------------------

    def hoverLeaveEvent(
        self,
        event
    ):

        self.setScale(
            1.0
        )

        super().hoverLeaveEvent(
            event
        )