"""
Graph Engine Metrics.

This module contains all geometry-related constants used
throughout the graph engine. Every graphical component
should reference these values instead of hardcoding sizes.
"""


class GraphMetrics:
    """Centralized dimensions for the Graph Engine."""

    # ==========================================================
    # Grid
    # ==========================================================

    GRID_SIZE = 20
    GRID_MAJOR_INTERVAL = 5

    # ==========================================================
    # Scene
    # ==========================================================

    SCENE_WIDTH = 20000
    SCENE_HEIGHT = 20000

    # ==========================================================
    # View
    # ==========================================================

    MIN_ZOOM = 0.20
    MAX_ZOOM = 3.50
    ZOOM_STEP = 1.15

    # ==========================================================
    # Node
    # ==========================================================

    NODE_WIDTH = 180
    NODE_MIN_HEIGHT = 80
    NODE_BORDER_RADIUS = 8
    NODE_BORDER_WIDTH = 2

    NODE_TITLE_HEIGHT = 32
    NODE_PADDING = 12

    # ==========================================================
    # Ports
    # ==========================================================

    PORT_RADIUS = 6
    PORT_SPACING = 24
    PORT_LABEL_MARGIN = 12
    PORT_HIT_RADIUS = 10

    # ==========================================================
    # Connections
    # ==========================================================

    CONNECTION_WIDTH = 2.5
    CONNECTION_SELECTED_WIDTH = 3.5

    CONNECTION_CONTROL_OFFSET = 80

    # ==========================================================
    # Selection
    # ==========================================================

    SELECTION_BORDER_WIDTH = 1.5

    # ==========================================================
    # Shadows
    # ==========================================================

    SHADOW_BLUR_RADIUS = 16
    SHADOW_OFFSET_X = 0
    SHADOW_OFFSET_Y = 4

    # ==========================================================
    # Animation
    # ==========================================================

    HOVER_ANIMATION_MS = 120
    SELECTION_ANIMATION_MS = 150

    # ==========================================================
    # Fonts
    # ==========================================================

    TITLE_FONT_SIZE = 10
    PORT_FONT_SIZE = 9
    DEFAULT_FONT_SIZE = 9