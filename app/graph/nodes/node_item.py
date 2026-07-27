"""
Graphical node item.
"""

from __future__ import annotations

from PySide6.QtCore import QRectF
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import (
    QGraphicsItem,
    QGraphicsObject,
    QStyleOptionGraphicsItem,
    QWidget,
)

from app.graph.models import (
    NodeModel,
    PortDirection,
)
from app.graph.ports import (
    PortItem,
    PortLabel,
)
from app.graph.styles import (
    GraphMetrics,
    GraphTheme,
)

from .node_layout import NodeLayout
from .title_item import TitleItem


class NodeItem(QGraphicsObject):
    """
    Graphics representation of a NodeModel.
    """

    def __init__(
        self,
        model: NodeModel,
        parent: QGraphicsItem | None = None,
    ) -> None:

        super().__init__(parent)

        self.model = model

        self.layout = NodeLayout(model)

        self.title_item = TitleItem(
            model.name,
            self,
        )

        self.port_items = []
        self.port_labels = []

        self._configure()

        self._build_ports()

        self._update_layout()

    # ---------------------------------------------------------

    def _configure(self):

        self.setFlags(

            QGraphicsItem.ItemIsMovable
            | QGraphicsItem.ItemIsSelectable
            | QGraphicsItem.ItemSendsGeometryChanges

        )

        self.setCacheMode(
            QGraphicsItem.DeviceCoordinateCache
        )

        self.setPos(
            self.model.x,
            self.model.y,
        )

    # ---------------------------------------------------------

    def _build_ports(self):

        self.port_items.clear()
        self.port_labels.clear()

        input_index = 0
        output_index = 0
        inout_index = 0

        for port in self.model.ports:

            item = PortItem(port, self)

            label = PortLabel(
                port.name,
                self,
            )

            self.port_items.append(item)
            self.port_labels.append(label)

            if port.direction == PortDirection.INPUT:

                pos = self.layout.input_port_position(
                    input_index
                )

                item.setPos(pos)

                label.place_left(
                    GraphMetrics.PORT_LABEL_MARGIN,
                    pos.y(),
                )

                input_index += 1

            elif port.direction == PortDirection.OUTPUT:

                pos = self.layout.output_port_position(
                    output_index
                )

                item.setPos(pos)

                label.place_right(
                    self.layout.width
                    - GraphMetrics.PORT_LABEL_MARGIN,
                    pos.y(),
                )

                output_index += 1

            else:

                pos = self.layout.inout_port_position(
                    inout_index
                )

                item.setPos(pos)

                label.place_left(
                    GraphMetrics.PORT_LABEL_MARGIN,
                    pos.y(),
                )

                inout_index += 1

    # ---------------------------------------------------------

    def _update_layout(self):

        self.title_item.center_in_width(
            self.layout.width
        )

    # ---------------------------------------------------------

    def boundingRect(self):

        return QRectF(
            0,
            0,
            self.layout.width,
            self.layout.height,
        )

    # ---------------------------------------------------------

    def paint(
        self,
        painter: QPainter,
        option: QStyleOptionGraphicsItem,
        widget: QWidget | None = None,
    ):

        painter.setRenderHint(
            QPainter.Antialiasing
        )

        rect = self.boundingRect()

        pen = (
            GraphTheme.NODE_SELECTED_PEN
            if self.isSelected()
            else GraphTheme.NODE_BORDER_PEN
        )

        painter.setPen(pen)

        painter.setBrush(
            GraphTheme.NODE_BRUSH
        )

        painter.drawRoundedRect(
            rect,
            8,
            8,
        )

    # ---------------------------------------------------------

    def itemChange(
        self,
        change,
        value,
    ):

        if (
            change
            == QGraphicsItem.ItemPositionHasChanged
        ):

            pos = self.pos()

            self.model.set_position(
                pos.x(),
                pos.y(),
            )

        return super().itemChange(
            change,
            value,
        )

    # ---------------------------------------------------------

    def refresh(self):

        self.title_item.text = self.model.name

        self._update_layout()

        self.update()

    # ---------------------------------------------------------

    @property
    def node_model(self):

        return self.model