"""
Graphics item representing a connection between two ports.
"""

from __future__ import annotations

from PySide6.QtCore import QRectF
from PySide6.QtGui import (
    QPainter,
    QPainterPath,
)
from PySide6.QtWidgets import (
    QGraphicsItem,
    QGraphicsPathItem,
    QStyleOptionGraphicsItem,
    QWidget,
)

from app.graph.models import ConnectionModel
from app.graph.styles import GraphTheme

from .bezier import BezierBuilder


class ConnectionItem(QGraphicsPathItem):
    """
    Graphics representation of a ConnectionModel.
    """

    def __init__(
        self,
        model: ConnectionModel,
        start_port,
        end_port,
        parent: QGraphicsItem | None = None,
    ) -> None:

        super().__init__(parent)

        self.model = model

        self.start_port = start_port
        self.end_port = end_port

        self.setFlag(
            QGraphicsItem.ItemIsSelectable,
            True,
        )

        self.setZValue(-1)

        self.update_path()

    # ---------------------------------------------------------

    def update_path(self) -> None:
        """
        Recalculate the Bezier path.
        """

        start = self.start_port.center_scene_position
        end = self.end_port.center_scene_position

        path = BezierBuilder.build(
            start,
            end,
        )

        self.setPath(path)

    # ---------------------------------------------------------

    def paint(
        self,
        painter: QPainter,
        option: QStyleOptionGraphicsItem,
        widget: QWidget | None = None,
    ) -> None:

        painter.setRenderHint(
            QPainter.Antialiasing
        )

        if self.isSelected():

            pen = GraphTheme.CONNECTION_SELECTED_PEN

        else:

            pen = GraphTheme.CONNECTION_PEN

        painter.setPen(pen)

        painter.setBrush(
            painter.brush()
        )

        painter.drawPath(
            self.path()
        )

    # ---------------------------------------------------------

    def boundingRect(self) -> QRectF:

        return self.path().boundingRect()

    # ---------------------------------------------------------

    def shape(self) -> QPainterPath:
        """
        Wider hit area for easier selection.
        """

        return self.path()

    # ---------------------------------------------------------

    @property
    def connection_model(self):

        return self.model