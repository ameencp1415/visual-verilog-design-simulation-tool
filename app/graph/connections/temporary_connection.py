"""
Temporary wire shown while the user is dragging
from one port to another.
"""

from __future__ import annotations

from PySide6.QtCore import QPointF
from PySide6.QtWidgets import QGraphicsPathItem

from app.graph.styles import GraphTheme

from .bezier import BezierBuilder


class TemporaryConnection(QGraphicsPathItem):
    """
    Displays the live wire while dragging.
    """

    def __init__(self):

        super().__init__()

        self.start = QPointF()
        self.end = QPointF()

        self.setPen(
            GraphTheme.CONNECTION_ACTIVE_PEN
        )

        self.setZValue(-1)

    def set_points(
        self,
        start: QPointF,
        end: QPointF,
    ):

        self.start = start
        self.end = end

        self.setPath(
            BezierBuilder.build(
                start,
                end,
            )
        )