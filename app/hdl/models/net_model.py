"""
net_model.py

Defines the HDL NetModel class.
"""

from dataclasses import dataclass, field


@dataclass(slots=True)
class NetModel:
    """
    Represents a Verilog net (wire).
    """

    name: str

    width: int = 1

    source: tuple[str, str] | None = None

    destinations: list[tuple[str, str]] = field(default_factory=list)

    documentation: str = ""

    # --------------------------------------------------
    # Connections
    # --------------------------------------------------

    def set_source(self, instance_name: str, port_name: str) -> None:
        """
        Set the source of the net.
        """

        self.source = (instance_name, port_name)

    def add_destination(self, instance_name: str, port_name: str) -> None:
        """
        Add a destination connection.
        """

        connection = (instance_name, port_name)

        if connection not in self.destinations:
            self.destinations.append(connection)

    def remove_destination(self, instance_name: str, port_name: str) -> bool:
        """
        Remove a destination.
        """

        connection = (instance_name, port_name)

        if connection in self.destinations:
            self.destinations.remove(connection)
            return True

        return False

    @property
    def is_bus(self) -> bool:
        """
        Return True if this net is a bus.
        """

        return self.width > 1

    @property
    def msb(self) -> int:
        """
        Most significant bit.
        """

        return self.width - 1

    @property
    def lsb(self) -> int:
        """
        Least significant bit.
        """

        return 0

    def __str__(self) -> str:

        bus = ""

        if self.is_bus:
            bus = f"[{self.msb}:0] "

        return f"wire {bus}{self.name}"