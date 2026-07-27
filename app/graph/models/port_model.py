"""
Graph Port Model.

Represents a graphical port belonging to a node.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from .enums import PortDirection
from .ids import GraphIDGenerator

if TYPE_CHECKING:
    from .connection_model import ConnectionModel
    from .node_model import NodeModel


@dataclass(slots=True)
class PortModel:
    """
    Graphical port attached to a node.

    This model stores only graph-related information.
    HDL-specific information belongs to hdl.models.PortModel.
    """

    name: str
    direction: PortDirection

    id: str = field(default_factory=GraphIDGenerator.next_port_id)

    node: NodeModel | None = None

    connections: list["ConnectionModel"] = field(default_factory=list)

    enabled: bool = True

    # ---------------------------------------------------------
    # Properties
    # ---------------------------------------------------------

    @property
    def connection_count(self) -> int:
        """Return the number of connected wires."""

        return len(self.connections)

    @property
    def is_connected(self) -> bool:
        """Return True if at least one connection exists."""

        return bool(self.connections)

    # ---------------------------------------------------------
    # Connection Management
    # ---------------------------------------------------------

    def add_connection(
        self,
        connection: "ConnectionModel",
    ) -> None:
        """
        Register a new connection.
        """

        if connection not in self.connections:
            self.connections.append(connection)

    def remove_connection(
        self,
        connection: "ConnectionModel",
    ) -> None:
        """
        Remove an existing connection.
        """

        if connection in self.connections:
            self.connections.remove(connection)

    def clear_connections(self) -> None:
        """
        Remove all registered connections.
        """

        self.connections.clear()

    # ---------------------------------------------------------
    # Validation
    # ---------------------------------------------------------

    def can_connect(self, other: "PortModel") -> bool:
        """
        Basic validation before creating a connection.
        """

        if other is self:
            return False

        if not self.enabled:
            return False

        if not other.enabled:
            return False

        if self.direction == other.direction:
            return False

        return True

    # ---------------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"PortModel("
            f"id='{self.id}', "
            f"name='{self.name}', "
            f"direction={self.direction.name})"
        )