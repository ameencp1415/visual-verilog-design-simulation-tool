"""
Graphics Scene for the Graph Engine.
"""

from __future__ import annotations

from PySide6.QtCore import QRectF
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QGraphicsScene

from app.graph.document import GraphDocument
from app.graph.grid import GridRenderer
from app.graph.styles import GraphColors, GraphMetrics


class GraphicsScene(QGraphicsScene):
    """
    Main graphics scene.

    Owns a GraphDocument that stores the logical graph model.
    """

    def __init__(self, parent=None):
        super().__init__(parent)

        self.document = GraphDocument()

        self._grid = GridRenderer()

        self._initialize_scene()

    # ---------------------------------------------------------

    @property
    def graph_document(self):
        return self.document

    @property
    def graph_model(self):
        return self.document.model

    # ---------------------------------------------------------

    def _initialize_scene(self):

        width = GraphMetrics.SCENE_WIDTH
        height = GraphMetrics.SCENE_HEIGHT

        self.setSceneRect(
            QRectF(
                -width / 2,
                -height / 2,
                width,
                height,
            )
        )

        self.setBackgroundBrush(GraphColors.BACKGROUND)

    # ---------------------------------------------------------

    @property
    def grid(self):
        return self._grid

    # ---------------------------------------------------------

    def drawBackground(
        self,
        painter,
        rect,
    ):

        super().drawBackground(
            painter,
            rect,
        )

        self._grid.draw(
            painter,
            rect,
        )

    # ---------------------------------------------------------

    def clear_graph(self):

        self.document.clear()

        self.clear()

    def reset_view(self):

        pass