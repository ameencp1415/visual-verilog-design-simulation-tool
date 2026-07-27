"""
Graphics title item for a graph node.
"""

from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QGraphicsTextItem,
)

from app.graph.styles import (
    GraphColors,
    GraphTheme,
)


class TitleItem(QGraphicsTextItem):
    """
    Displays the title of a graph node.

    This item is owned by NodeItem.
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
            GraphColors.NODE_TITLE
        )

        self.setFont(
            GraphTheme.TITLE_FONT
        )

        self.setTextInteractionFlags(
            Qt.NoTextInteraction
        )

    # ---------------------------------------------------------

    @property
    def text(self) -> str:
        """
        Return current title.
        """

        return self.toPlainText()

    @text.setter
    def text(
        self,
        value: str,
    ) -> None:

        self.setPlainText(value)

    # ---------------------------------------------------------

    def center_in_width(
        self,
        width: float,
    ) -> None:
        """
        Horizontally center the title inside a node.
        """

        rect = self.boundingRect()

        x = (width - rect.width()) / 2

        self.setPos(x, 6)

    # ---------------------------------------------------------

    def set_color(
        self,
        color: QColor,
    ) -> None:
        """
        Change title color.
        """

        self.setDefaultTextColor(color)