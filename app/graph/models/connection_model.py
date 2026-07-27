"""
Graph Connection Model.

Represents a connection between two graph ports.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from .ids import GraphIDGenerator

if TYPE_CHECKING:
    from .port_model import PortModel


@dataclass(slots=True)
class ConnectionModel:
    """
    Represents a connection between two ports.
    """

    source: "PortModel"

    destination: "PortModel"

    id: str = field(
        default_factory=GraphIDGenerator.next_connection_id
    )

    enabled: bool = True

    # ---------------------------------------------------------
    # Validation
    # ---------------------------------------------------------

    def is_valid(self) -> bool:
        """
        Validate the connection.
        """

        return self.source.can_connect(self.destination)

    # ---------------------------------------------------------
    # Registration
    # ---------------------------------------------------------

    def connect(self) -> None:
        """
        Register this connection with both ports.
        """

        self.source.add_connection(self)
        self.destination.add_connection(self)

    def disconnect(self) -> None:
        """
        Remove this connection from both ports.
        """

        self.source.remove_connection(self)
        self.destination.remove_connection(self)

    # ---------------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"ConnectionModel("
            f"id='{self.id}', "
            f"{self.source.name} -> "
            f"{self.destination.name})"
        )