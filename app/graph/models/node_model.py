"""
Graph Node Model.

Represents a node in the graph.

A node is the visual representation of an HDL module.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING

from .ids import GraphIDGenerator

if TYPE_CHECKING:
    from app.hdl.models.module_model import ModuleModel
    from .port_model import PortModel


@dataclass(slots=True)
class NodeModel:
    """
    Graph node.

    Stores only graph data.
    """

    name: str

    x: float = 0.0
    y: float = 0.0

    id: str = field(default_factory=GraphIDGenerator.next_node_id)

    module: "ModuleModel | None" = None

    ports: list["PortModel"] = field(default_factory=list)

    selected: bool = False

    enabled: bool = True

    # ---------------------------------------------------------
    # Position
    # ---------------------------------------------------------

    def set_position(
        self,
        x: float,
        y: float,
    ) -> None:
        """
        Set node position.
        """

        self.x = x
        self.y = y

    @property
    def position(self) -> tuple[float, float]:
        """
        Return node position.
        """

        return (self.x, self.y)

    # ---------------------------------------------------------
    # Port Management
    # ---------------------------------------------------------

    def add_port(
        self,
        port: "PortModel",
    ) -> None:
        """
        Add a port to this node.
        """

        if port not in self.ports:
            port.node = self
            self.ports.append(port)

    def remove_port(
        self,
        port: "PortModel",
    ) -> None:
        """
        Remove a port.
        """

        if port in self.ports:
            port.node = None
            self.ports.remove(port)

    def get_port(
        self,
        name: str,
    ) -> "PortModel | None":
        """
        Find a port by name.
        """

        for port in self.ports:
            if port.name == name:
                return port

        return None

    @property
    def input_ports(self) -> list["PortModel"]:
        """
        Return all input ports.
        """

        from .enums import PortDirection

        return [
            port
            for port in self.ports
            if port.direction == PortDirection.INPUT
        ]

    @property
    def output_ports(self) -> list["PortModel"]:
        """
        Return all output ports.
        """

        from .enums import PortDirection

        return [
            port
            for port in self.ports
            if port.direction == PortDirection.OUTPUT
        ]

    @property
    def inout_ports(self) -> list["PortModel"]:
        """
        Return all bidirectional ports.
        """

        from .enums import PortDirection

        return [
            port
            for port in self.ports
            if port.direction == PortDirection.INOUT
        ]

    @property
    def port_count(self) -> int:
        """
        Number of ports.
        """

        return len(self.ports)

    # ---------------------------------------------------------

    def __repr__(self) -> str:
        return (
            f"NodeModel("
            f"id='{self.id}', "
            f"name='{self.name}', "
            f"ports={len(self.ports)})"
        )