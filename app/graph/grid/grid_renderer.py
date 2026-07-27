"""
Grid renderer for the Graph Engine.

Draws:
- Minor grid
- Major grid
- Origin axes

The renderer is independent of the graphics scene and
can be reused by any QGraphicsScene.
"""

from __future__ import annotations

from PySide6.QtCore import QPointF, QRectF
from PySide6.QtGui import QPainter

from app.graph.styles import GraphMetrics, GraphTheme


class GridRenderer:
    """
    Responsible for rendering the scene background grid.
    """

    def __init__(self) -> None:
        self._grid_size = GraphMetrics.GRID_SIZE
        self._major_interval = GraphMetrics.GRID_MAJOR_INTERVAL

    @property
    def grid_size(self) -> int:
        return self._grid_size

    @property
    def major_interval(self) -> int:
        return self._major_interval

    def draw(self, painter: QPainter, rect: QRectF) -> None:
        """
        Draw the complete grid.

        Parameters
        ----------
        painter:
            Scene painter.

        rect:
            Visible scene rectangle.
        """

        self._draw_minor_grid(painter, rect)
        self._draw_major_grid(painter, rect)
        self._draw_origin_axes(painter, rect)

    # ---------------------------------------------------------

    def _draw_minor_grid(
        self,
        painter: QPainter,
        rect: QRectF,
    ) -> None:

        left = int(rect.left()) - (int(rect.left()) % self._grid_size)
        top = int(rect.top()) - (int(rect.top()) % self._grid_size)

        painter.setPen(GraphTheme.GRID_MINOR_PEN)

        x = left
        while x <= rect.right():
            painter.drawLine(
                QPointF(x, rect.top()),
                QPointF(x, rect.bottom()),
            )
            x += self._grid_size

        y = top
        while y <= rect.bottom():
            painter.drawLine(
                QPointF(rect.left(), y),
                QPointF(rect.right(), y),
            )
            y += self._grid_size

    # ---------------------------------------------------------

    def _draw_major_grid(
        self,
        painter: QPainter,
        rect: QRectF,
    ) -> None:

        spacing = self._grid_size * self._major_interval

        left = int(rect.left()) - (int(rect.left()) % spacing)
        top = int(rect.top()) - (int(rect.top()) % spacing)

        painter.setPen(GraphTheme.GRID_MAJOR_PEN)

        x = left
        while x <= rect.right():
            painter.drawLine(
                QPointF(x, rect.top()),
                QPointF(x, rect.bottom()),
            )
            x += spacing

        y = top
        while y <= rect.bottom():
            painter.drawLine(
                QPointF(rect.left(), y),
                QPointF(rect.right(), y),
            )
            y += spacing

    # ---------------------------------------------------------

    def _draw_origin_axes(
        self,
        painter: QPainter,
        rect: QRectF,
    ) -> None:

        painter.setPen(GraphTheme.GRID_ORIGIN_PEN)

        if rect.left() <= 0 <= rect.right():
            painter.drawLine(
                QPointF(0, rect.top()),
                QPointF(0, rect.bottom()),
            )

        if rect.top() <= 0 <= rect.bottom():
            painter.drawLine(
                QPointF(rect.left(), 0),
                QPointF(rect.right(), 0),
            )