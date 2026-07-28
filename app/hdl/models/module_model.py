"""
module_model.py

Defines the HDL ModuleModel class.
"""

from dataclasses import dataclass, field

from app.hdl.models.parameter_model import ParameterModel
from app.hdl.models.port_model import PortModel


@dataclass(slots=True)
class ModuleModel:
    """
    Represents a Verilog module.
    """

    name: str

    # New field
    category: str = "User Modules"

    parameters: list[ParameterModel] = field(default_factory=list)

    ports: list[PortModel] = field(default_factory=list)

    documentation: str = ""

    # --------------------------------------------------
    # Parameter Operations
    # --------------------------------------------------

    def add_parameter(self, parameter: ParameterModel) -> None:
        """Add a parameter to the module."""
        self.parameters.append(parameter)

    def remove_parameter(self, name: str) -> bool:
        """Remove a parameter by name."""

        for parameter in self.parameters:

            if parameter.name == name:
                self.parameters.remove(parameter)
                return True

        return False

    def get_parameter(self, name: str) -> ParameterModel | None:
        """Return a parameter by name."""

        for parameter in self.parameters:

            if parameter.name == name:
                return parameter

        return None

    # --------------------------------------------------
    # Port Operations
    # --------------------------------------------------

    def add_port(self, port: PortModel) -> None:
        """Add a port to the module."""
        self.ports.append(port)

    def remove_port(self, name: str) -> bool:
        """Remove a port by name."""

        for port in self.ports:

            if port.name == name:
                self.ports.remove(port)
                return True

        return False

    def get_port(self, name: str) -> PortModel | None:
        """Return a port by name."""

        for port in self.ports:

            if port.name == name:
                return port

        return None

    # --------------------------------------------------
    # Properties
    # --------------------------------------------------

    @property
    def input_ports(self) -> list[PortModel]:
        """Return all input ports."""

        return [
            port
            for port in self.ports
            if port.direction.value == "input"
        ]

    @property
    def output_ports(self) -> list[PortModel]:
        """Return all output ports."""

        return [
            port
            for port in self.ports
            if port.direction.value == "output"
        ]

    @property
    def inout_ports(self) -> list[PortModel]:
        """Return all bidirectional ports."""

        return [
            port
            for port in self.ports
            if port.direction.value == "inout"
        ]

    def __str__(self) -> str:

        return (
            f"Module("
            f"name='{self.name}', "
            f"category='{self.category}', "
            f"ports={len(self.ports)}, "
            f"parameters={len(self.parameters)})"
        )