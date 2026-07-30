"""
Logical endpoint of a circuit net.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.circuit.instance import CircuitInstance
    from app.hdl.models.port_model import PortModel


@dataclass(slots=True)
class Endpoint:
    """
    One endpoint of an electrical net.

    References:
        - one circuit instance
        - one HDL module port
    """

    instance: "CircuitInstance"
    port: "PortModel"

    @property
    def port_name(self) -> str:
        return self.port.name

    @property
    def direction(self):
        return self.port.direction

    @property
    def width(self) -> int:
        return self.port.width

    def __repr__(self) -> str:
        return (
            f"{self.instance.instance_name}."
            f"{self.port.name}"
        )