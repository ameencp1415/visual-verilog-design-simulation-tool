"""
Wire routing helpers.
"""

from __future__ import annotations

from PySide6.QtCore import QPointF


class ConnectionRouter:
    """
    Future routing engine.

    Currently returns direct endpoints.
    """

    @staticmethod
    def endpoints(
        start: QPointF,
        end: QPointF,
    ):

        return start, end