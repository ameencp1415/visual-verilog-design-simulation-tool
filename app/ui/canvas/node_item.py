from uuid import uuid4

from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QColor, QBrush, QPen, QFont
from PySide6.QtWidgets import (
    QGraphicsItem,
    QGraphicsSimpleTextItem
)

from app.ui.canvas.port_item import PortItem


class NodeItem(QGraphicsItem):
    """
    Visual node representing an HDL module.

    This class only handles GUI behaviour.
    It keeps a reference to the backend Graph NodeModel.
    """

    PORT_SPACING = 25
    HEADER_HEIGHT = 35
    WIDTH = 170
    MARGIN = 15

    def __init__(
        self,
        title
    ):
        super().__init__()

        # ------------------------------------------------
        # GUI Identity
        # ------------------------------------------------

        self.node_id = str(uuid4())

        self.module_name = title

        self.instance_name = ""

        # ------------------------------------------------
        # Backend Graph Model Reference
        # ------------------------------------------------

        self.graph_node = None

        # ------------------------------------------------

        self.title = title

        self.input_ports = []

        self.output_ports = []

        self.height = self.HEADER_HEIGHT + 40

        self.setFlags(
            QGraphicsItem.ItemIsMovable |
            QGraphicsItem.ItemIsSelectable |
            QGraphicsItem.ItemSendsGeometryChanges
        )

        self.title_item = QGraphicsSimpleTextItem(
            title,
            self
        )

        self.title_item.setFont(
            QFont(
                "Arial",
                10,
                QFont.Bold
            )
        )

        self.title_item.setBrush(
            Qt.white
        )

        self.title_item.setPos(
            10,
            8
        )

    # ---------------------------------------------------------

    def boundingRect(self):

        return QRectF(
            0,
            0,
            self.WIDTH,
            self.height
        )

    # ---------------------------------------------------------

    def paint(
        self,
        painter,
        option,
        widget
    ):

        painter.setPen(
            QPen(
                Qt.black,
                2
            )
        )

        painter.setBrush(
            QBrush(
                QColor(
                    60,
                    60,
                    60
                )
            )
        )

        painter.drawRoundedRect(
            self.boundingRect(),
            8,
            8
        )

        painter.setBrush(
            QBrush(
                QColor(
                    70,
                    120,
                    180
                )
            )
        )

        painter.drawRoundedRect(
            0,
            0,
            self.WIDTH,
            self.HEADER_HEIGHT,
            8,
            8
        )

    # ---------------------------------------------------------

    def add_input_port(
        self,
        name
    ):

        port = PortItem(
            name=name,
            direction="input",
            node_id=self.node_id,
            parent=self
        )

        label = QGraphicsSimpleTextItem(
            name,
            self
        )

        self.input_ports.append(
            (
                port,
                label
            )
        )

        self.update_layout()

        return port

    # ---------------------------------------------------------

    def add_output_port(
        self,
        name
    ):

        port = PortItem(
            name=name,
            direction="output",
            node_id=self.node_id,
            parent=self
        )

        label = QGraphicsSimpleTextItem(
            name,
            self
        )

        self.output_ports.append(
            (
                port,
                label
            )
        )

        self.update_layout()

        return port

    # ---------------------------------------------------------

    def get_all_ports(self):

        ports = []

        for port, _ in self.input_ports:
            ports.append(port)

        for port, _ in self.output_ports:
            ports.append(port)

        return ports

    # ---------------------------------------------------------

    def update_layout(self):

        total = max(
            len(self.input_ports),
            len(self.output_ports)
        )

        self.prepareGeometryChange()

        self.height = (
            self.HEADER_HEIGHT +
            total * self.PORT_SPACING +
            self.MARGIN
        )

        for i, (port, label) in enumerate(
            self.input_ports
        ):

            y = (
                self.HEADER_HEIGHT +
                self.PORT_SPACING / 2 +
                i * self.PORT_SPACING
            )

            port.setPos(
                0,
                y
            )

            label.setPos(
                15,
                y - 8
            )

        for i, (port, label) in enumerate(
            self.output_ports
        ):

            y = (
                self.HEADER_HEIGHT +
                self.PORT_SPACING / 2 +
                i * self.PORT_SPACING
            )

            port.setPos(
                self.WIDTH,
                y
            )

            width = label.boundingRect().width()

            label.setPos(
                self.WIDTH - width - 15,
                y - 8
            )

    # ---------------------------------------------------------

    def itemChange(
        self,
        change,
        value
    ):

        if change == QGraphicsItem.ItemPositionHasChanged:

            for port, _ in self.input_ports:
                port.update_connected_wires()

            for port, _ in self.output_ports:
                port.update_connected_wires()

            #
            # Synchronize backend graph node position
            #

            if self.graph_node is not None:

                self.graph_node.set_position(
                    value.x(),
                    value.y()
                )

        return super().itemChange(
            change,
            value
        )