"""
instance_model.py

Defines the HDL InstanceModel class.
"""

from dataclasses import dataclass, field

from app.hdl.models.module_model import ModuleModel


@dataclass(slots=True)
class InstanceModel:
    """
    Represents an instantiated Verilog module.
    """

    name: str

    module: ModuleModel

    parameter_overrides: dict[str, object] = field(default_factory=dict)

    x: float = 0.0
    y: float = 0.0

    documentation: str = ""

    # --------------------------------------------------
    # Parameter Overrides
    # --------------------------------------------------

    def set_parameter(self, name: str, value: object) -> None:
        """Override a module parameter."""

        self.parameter_overrides[name] = value

    def remove_parameter(self, name: str) -> bool:
        """Remove a parameter override."""

        if name in self.parameter_overrides:
            del self.parameter_overrides[name]
            return True

        return False

    def get_parameter(self, name: str) -> object | None:
        """Return a parameter override."""

        return self.parameter_overrides.get(name)

    @property
    def ports(self):
        """Return the ports of the referenced module."""

        return self.module.ports

    def __str__(self) -> str:

        return (
            f"Instance("
            f"name='{self.name}', "
            f"module='{self.module.name}')"
        )