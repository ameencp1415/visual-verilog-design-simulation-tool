"""
Bezier curve utilities.
"""

from __future__ import annotations

from PySide6.QtCore import QPointF
from PySide6.QtGui import QPainterPath


class BezierBuilder:
    """
    Utility for building smooth cubic Bezier paths.
    """

    @staticmethod
    def build(
        start: QPointF,
        end: QPointF,
    ) -> QPainterPath:

        path = QPainterPath(start)

        dx = abs(end.x() - start.x())

        control = max(60.0, dx * 0.5)

        c1 = QPointF(
            start.x() + control,
            start.y(),
        )

        c2 = QPointF(
            end.x() - control,
            end.y(),
        )

        path.cubicTo(
            c1,
            c2,
            end,
        )

        return path