"""
Graph Engine Theme.

Provides reusable Qt objects (pens, brushes, fonts)
used throughout the Graph Engine.
"""

from PySide6.QtCore import Qt
from PySide6.QtGui import (
    QBrush,
    QColor,
    QFont,
    QPen,
)

from .colors import GraphColors
from .metrics import GraphMetrics


class GraphTheme:
    """Shared styling objects for the Graph Engine."""

    # ==========================================================
    # Fonts
    # ==========================================================

    TITLE_FONT = QFont("Segoe UI", GraphMetrics.TITLE_FONT_SIZE)
    TITLE_FONT.setBold(True)

    DEFAULT_FONT = QFont("Segoe UI", GraphMetrics.DEFAULT_FONT_SIZE)

    PORT_FONT = QFont("Segoe UI", GraphMetrics.PORT_FONT_SIZE)

    # ==========================================================
    # Background Brushes
    # ==========================================================

    BACKGROUND_BRUSH = QBrush(GraphColors.BACKGROUND)

    NODE_BRUSH = QBrush(GraphColors.NODE_BACKGROUND)

    INPUT_PORT_BRUSH = QBrush(GraphColors.INPUT_PORT)

    OUTPUT_PORT_BRUSH = QBrush(GraphColors.OUTPUT_PORT)

    INOUT_PORT_BRUSH = QBrush(GraphColors.INOUT_PORT)

    SELECTION_BRUSH = QBrush(GraphColors.SELECTION_RECT)

    # ==========================================================
    # Grid Pens
    # ==========================================================

    GRID_MINOR_PEN = QPen(GraphColors.GRID_MINOR)
    GRID_MINOR_PEN.setWidth(1)
    GRID_MINOR_PEN.setCosmetic(True)

    GRID_MAJOR_PEN = QPen(GraphColors.GRID_MAJOR)
    GRID_MAJOR_PEN.setWidth(1)
    GRID_MAJOR_PEN.setCosmetic(True)

    GRID_ORIGIN_PEN = QPen(GraphColors.GRID_ORIGIN)
    GRID_ORIGIN_PEN.setWidth(2)
    GRID_ORIGIN_PEN.setCosmetic(True)

    # ==========================================================
    # Node Pens
    # ==========================================================

    NODE_BORDER_PEN = QPen(
        GraphColors.NODE_BORDER,
        GraphMetrics.NODE_BORDER_WIDTH,
    )

    NODE_SELECTED_PEN = QPen(
        GraphColors.NODE_SELECTED,
        GraphMetrics.NODE_BORDER_WIDTH,
    )

    NODE_HOVER_PEN = QPen(
        GraphColors.NODE_HOVER,
        GraphMetrics.NODE_BORDER_WIDTH,
    )

    # ==========================================================
    # Port Pens
    # ==========================================================

    PORT_BORDER_PEN = QPen(GraphColors.PORT_BORDER)
    PORT_BORDER_PEN.setWidth(1)

    PORT_HOVER_PEN = QPen(GraphColors.PORT_HOVER)
    PORT_HOVER_PEN.setWidth(2)

    # ==========================================================
    # Connection Pens
    # ==========================================================

    CONNECTION_PEN = QPen(
        GraphColors.CONNECTION,
        GraphMetrics.CONNECTION_WIDTH,
        Qt.SolidLine,
        Qt.RoundCap,
        Qt.RoundJoin,
    )

    CONNECTION_SELECTED_PEN = QPen(
        GraphColors.CONNECTION_SELECTED,
        GraphMetrics.CONNECTION_SELECTED_WIDTH,
        Qt.SolidLine,
        Qt.RoundCap,
        Qt.RoundJoin,
    )

    CONNECTION_ACTIVE_PEN = QPen(
        GraphColors.CONNECTION_ACTIVE,
        GraphMetrics.CONNECTION_SELECTED_WIDTH,
        Qt.SolidLine,
        Qt.RoundCap,
        Qt.RoundJoin,
    )

    CONNECTION_INVALID_PEN = QPen(
        GraphColors.CONNECTION_INVALID,
        GraphMetrics.CONNECTION_WIDTH,
        Qt.DashLine,
        Qt.RoundCap,
        Qt.RoundJoin,
    )

    # ==========================================================
    # Selection
    # ==========================================================

    SELECTION_PEN = QPen(
        GraphColors.SELECTION_BORDER,
        GraphMetrics.SELECTION_BORDER_WIDTH,
        Qt.DashLine,
    )

    # ==========================================================
    # Helper Methods
    # ==========================================================

    @staticmethod
    def port_brush(direction: str) -> QBrush:
        """
        Return the brush corresponding to a port direction.

        Parameters
        ----------
        direction : str
            "input", "output", or "inout"

        Returns
        -------
        QBrush
        """

        direction = direction.lower()

        if direction == "input":
            return GraphTheme.INPUT_PORT_BRUSH

        if direction == "output":
            return GraphTheme.OUTPUT_PORT_BRUSH

        if direction == "inout":
            return GraphTheme.INOUT_PORT_BRUSH

        return QBrush(QColor(180, 180, 180))