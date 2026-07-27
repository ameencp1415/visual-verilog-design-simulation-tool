"""
Graphical port item.

Represents an input, output, or inout port.
"""

from __future__ import annotations

from PySide6.QtCore import QRectF
from PySide6.QtGui import QBrush, QPainter
from PySide6.QtWidgets import (
    QGraphicsItem,
    QGraphicsObject,
    QStyleOptionGraphicsItem,
    QWidget,
)

from app.graph.models import (
    PortDirection,
    PortModel,
)
from app.graph.styles import (
    GraphMetrics,
    GraphTheme,
)


class PortItem(QGraphicsObject):
    """
    Graphics representation of a PortModel.
    """

    def __init__(
        self,
        model: PortModel,
        parent: QGraphicsItem | None = None,
    ) -> None:
        super().__init__(parent)

        self.model = model

        self.setAcceptHoverEvents(True)

        self._hover = False

    # ---------------------------------------------------------
    # Geometry
    # ---------------------------------------------------------

    def boundingRect(self) -> QRectF:

        r = GraphMetrics.PORT_HIT_RADIUS

        return QRectF(
            -r,
            -r,
            r * 2,
            r * 2,
        )

    # ---------------------------------------------------------
    # Painting
    # ---------------------------------------------------------

    def paint(
        self,
        painter: QPainter,
        option: QStyleOptionGraphicsItem,
        widget: QWidget | None = None,
    ) -> None:

        painter.setRenderHint(QPainter.Antialiasing)

        radius = GraphMetrics.PORT_RADIUS

        rect = QRectF(
            -radius,
            -radius,
            radius * 2,
            radius * 2,
        )

        painter.setPen(
            GraphTheme.PORT_BORDER_PEN
        )

        if self._hover:

            painter.setBrush(
                GraphTheme.PORT_HOVER_PEN.color()
            )

        else:

            painter.setBrush(
                GraphTheme.port_brush(
                    self.model.direction.name
                )
            )

        painter.drawEllipse(rect)

    # ---------------------------------------------------------
    # Hover
    # ---------------------------------------------------------

    def hoverEnterEvent(self, event):

        self._hover = True

        self.update()

        super().hoverEnterEvent(event)

    def hoverLeaveEvent(self, event):

        self._hover = False

        self.update()

        super().hoverLeaveEvent(event)

    # ---------------------------------------------------------
    # Helpers
    # ---------------------------------------------------------

    @property
    def center_scene_position(self):
        """
        Center of the port in scene coordinates.
        """

        return self.mapToScene(0, 0)

    @property
    def port_model(self) -> PortModel:
        return self.model