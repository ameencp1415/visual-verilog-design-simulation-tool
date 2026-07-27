"""
Graphics label for a node port.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGraphicsTextItem

from app.graph.styles import GraphColors, GraphTheme


class PortLabel(QGraphicsTextItem):
    """
    Displays the name of a graph port.
    """

    def __init__(
        self,
        text: str,
        parent=None,
    ) -> None:
        super().__init__(text, parent)

        self._configure()

    # ---------------------------------------------------------

    def _configure(self) -> None:

        self.setDefaultTextColor(
            GraphColors.NODE_TEXT
        )

        self.setFont(
            GraphTheme.PORT_FONT
        )

        self.setTextInteractionFlags(
            Qt.NoTextInteraction
        )

    # ---------------------------------------------------------

    @property
    def text(self) -> str:
        return self.toPlainText()

    @text.setter
    def text(
        self,
        value: str,
    ) -> None:

        self.setPlainText(value)

    # ---------------------------------------------------------

    def place_left(
        self,
        x: float,
        y: float,
    ) -> None:
        """
        Place the label to the right of an input port.
        """

        self.setPos(x, y - self.boundingRect().height() / 2)

    def place_right(
        self,
        x: float,
        y: float,
    ) -> None:
        """
        Place the label to the left of an output port.
        """

        width = self.boundingRect().width()

        self.setPos(
            x - width,
            y - self.boundingRect().height() / 2,
        )