"""
Central color definitions for the Graph Engine.

Every graphical component (scene, nodes, ports,
connections, selection, etc.) must use colors
defined here.

Changing a value in this file automatically updates
the entire application's appearance.
"""

from PySide6.QtGui import QColor


class GraphColors:
    """
    Global color palette for the Graph Engine.
    """

    # ==========================================================
    # Scene Background
    # ==========================================================

    BACKGROUND = QColor(32, 34, 37)

    # ==========================================================
    # Grid
    # ==========================================================

    GRID_MINOR = QColor(48, 50, 54)

    GRID_MAJOR = QColor(64, 67, 72)

    GRID_ORIGIN = QColor(90, 90, 90)

    # ==========================================================
    # Node
    # ==========================================================

    NODE_BACKGROUND = QColor(56, 58, 64)

    NODE_BORDER = QColor(92, 99, 112)

    NODE_SELECTED = QColor(70, 130, 255)

    NODE_HOVER = QColor(110, 170, 255)

    NODE_TITLE = QColor(235, 235, 235)

    NODE_TEXT = QColor(210, 210, 210)

    NODE_SHADOW = QColor(0, 0, 0, 120)

    # ==========================================================
    # Ports
    # ==========================================================

    INPUT_PORT = QColor(76, 175, 80)

    OUTPUT_PORT = QColor(255, 152, 0)

    INOUT_PORT = QColor(156, 39, 176)

    PORT_BORDER = QColor(220, 220, 220)

    PORT_HOVER = QColor(255, 255, 255)

    PORT_DISABLED = QColor(120, 120, 120)

    # ==========================================================
    # Connections
    # ==========================================================

    CONNECTION = QColor(230, 230, 230)

    CONNECTION_SELECTED = QColor(0, 170, 255)

    CONNECTION_ACTIVE = QColor(255, 193, 7)

    CONNECTION_INVALID = QColor(220, 50, 47)

    CONNECTION_SHADOW = QColor(0, 0, 0, 90)

    # ==========================================================
    # Selection
    # ==========================================================

    SELECTION_RECT = QColor(70, 130, 255, 40)

    SELECTION_BORDER = QColor(70, 130, 255)

    # ==========================================================
    # Canvas
    # ==========================================================

    DROP_PREVIEW = QColor(70, 130, 255, 100)

    SNAP_GUIDE = QColor(255, 255, 255, 70)

    HOVER_GUIDE = QColor(255, 255, 255, 120)

    # ==========================================================
    # Status
    # ==========================================================

    SUCCESS = QColor(76, 175, 80)

    WARNING = QColor(255, 193, 7)

    ERROR = QColor(220, 50, 47)

    INFO = QColor(33, 150, 243)