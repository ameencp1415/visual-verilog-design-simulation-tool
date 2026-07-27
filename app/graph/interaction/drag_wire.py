"""
Stores the state of an active wire drag.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.graph.ports import PortItem


@dataclass(slots=True)
class DragWire:

    start_port: PortItem | None = None

    active: bool = False

    def begin(
        self,
        port: PortItem,
    ):

        self.start_port = port

        self.active = True

    def finish(self):

        self.start_port = None

        self.active = False