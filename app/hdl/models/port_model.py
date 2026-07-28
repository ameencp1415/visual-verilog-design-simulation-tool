"""
port_model.py

Defines the HDL PortModel class.
"""

from dataclasses import dataclass
from enum import Enum


class PortDirection(Enum):
    """Supported HDL port directions."""

    INPUT = "input"
    OUTPUT = "output"
    INOUT = "inout"


@dataclass(slots=True)
class PortModel:
    """
    Represents a Verilog module port.
    """

    name: str
    direction: PortDirection
    width: int = 1
    signed: bool = False
    description: str = ""

    @property
    def is_bus(self) -> bool:
        """Return True if the port is a bus."""
        return self.width > 1

    @property
    def msb(self) -> int:
        """Return the most significant bit index."""
        return self.width - 1

    @property
    def lsb(self) -> int:
        """Return the least significant bit index."""
        return 0

    def __str__(self) -> str:

        bus = ""

        if self.is_bus:
            bus = f"[{self.msb}:0] "

        sign = "signed " if self.signed else ""

        return (
            f"{self.direction.value} "
            f"{sign}"
            f"{bus}"
            f"{self.name}"
        )