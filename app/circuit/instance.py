"""
Logical circuit instance.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.hdl.models.module_model import ModuleModel
    from app.hdl.models.port_model import PortModel


@dataclass(slots=True)
class CircuitInstance:
    """
    Represents one instantiated HDL module.
    """

    instance_name: str
    module: "ModuleModel"

    x: float = 0.0
    y: float = 0.0

    @property
    def module_name(self) -> str:
        return self.module.name

    def get_port(
        self,
        name: str,
    ) -> "PortModel | None":
        """
        Return an HDL port by name.
        """

        for port in self.module.ports:
            if port.name == name:
                return port

        return None

    def __repr__(self) -> str:
        return (
            f"CircuitInstance("
            f"{self.instance_name}: "
            f"{self.module_name})"
        )