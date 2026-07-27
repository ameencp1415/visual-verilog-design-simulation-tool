"""
Graphics Scene for the Graph Engine.

Responsibilities
----------------
- Own the graph scene
- Draw the background grid
- Manage the scene rectangle
- Provide the foundation for graph items
"""

from __future__ import annotations

from PySide6.QtCore import QRectF
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QGraphicsScene

from app.graph.grid import GridRenderer
from app.graph.styles import GraphColors, GraphMetrics


class GraphicsScene(QGraphicsScene):
    """
    Main graphics scene used by the Graph Engine.
    """

    def __init__(self, parent=None) -> None:
        super().__init__(parent)

        self._grid = GridRenderer()

        self._initialize_scene()

    # ---------------------------------------------------------
    # Initialization
    # ---------------------------------------------------------

    def _initialize_scene(self) -> None:
        """
        Configure the scene.
        """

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
    # Properties
    # ---------------------------------------------------------

    @property
    def grid(self) -> GridRenderer:
        """
        Return the grid renderer.
        """
        return self._grid

    # ---------------------------------------------------------
    # Painting
    # ---------------------------------------------------------

    def drawBackground(
        self,
        painter: QPainter,
        rect: QRectF,
    ) -> None:
        """
        Draw the scene background.
        """

        super().drawBackground(painter, rect)

        self._grid.draw(painter, rect)

    # ---------------------------------------------------------
    # Future API
    # ---------------------------------------------------------

    def clear_graph(self) -> None:
        """
        Remove every graphical item.

        Reserved for future graph management.
        """
        self.clear()

    def reset_view(self) -> None:
        """
        Reserved for future functionality.

        The GraphicsView will later call this method
        when resetting the editor.
        """
        pass