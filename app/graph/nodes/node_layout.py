"""
Node layout calculations.

Responsible for computing the geometry of a node.

This class performs no painting.
"""

from __future__ import annotations

from dataclasses import dataclass

from PySide6.QtCore import QPointF

from app.graph.models import NodeModel
from app.graph.styles import GraphMetrics


@dataclass(slots=True)
class NodeLayout:
    """
    Computes the layout for a graph node.
    """

    node: NodeModel

    # ---------------------------------------------------------
    # Dimensions
    # ---------------------------------------------------------

    @property
    def width(self) -> float:
        return GraphMetrics.NODE_WIDTH

    @property
    def title_height(self) -> float:
        return GraphMetrics.NODE_TITLE_HEIGHT

    @property
    def body_padding(self) -> float:
        return GraphMetrics.NODE_PADDING

    @property
    def height(self) -> float:
        """
        Compute node height based on port count.
        """

        rows = max(
            len(self.node.input_ports),
            len(self.node.output_ports),
            len(self.node.inout_ports),
            1,
        )

        ports_height = rows * GraphMetrics.PORT_SPACING

        return max(
            GraphMetrics.NODE_MIN_HEIGHT,
            self.title_height
            + self.body_padding * 2
            + ports_height,
        )

    # ---------------------------------------------------------
    # Port Positions
    # ---------------------------------------------------------

    def input_port_position(
        self,
        index: int,
    ) -> QPointF:
        """
        Position of an input port.
        """

        y = (
            self.title_height
            + self.body_padding
            + index * GraphMetrics.PORT_SPACING
        )

        return QPointF(0, y)

    def output_port_position(
        self,
        index: int,
    ) -> QPointF:
        """
        Position of an output port.
        """

        y = (
            self.title_height
            + self.body_padding
            + index * GraphMetrics.PORT_SPACING
        )

        return QPointF(self.width, y)

    def inout_port_position(
        self,
        index: int,
    ) -> QPointF:
        """
        Position of an inout port.

        Currently placed on the left side.
        """

        y = (
            self.title_height
            + self.body_padding
            + index * GraphMetrics.PORT_SPACING
        )

        return QPointF(0, y)

    # ---------------------------------------------------------
    # Helpers
    # ---------------------------------------------------------

    @property
    def title_y(self) -> float:
        """
        Top margin for the title.
        """

        return 6.0

    @property
    def body_top(self) -> float:
        """
        Start of node body.
        """

        return self.title_height