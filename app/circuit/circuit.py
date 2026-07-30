"""
Logical circuit.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .instance import CircuitInstance
from .net import Net


@dataclass(slots=True)
class Circuit:
    """
    Root logical circuit.
    """

    instances: list[CircuitInstance] = field(default_factory=list)

    nets: list[Net] = field(default_factory=list)

    # ---------------------------------------------------------
    # Instances
    # ---------------------------------------------------------

    def add_instance(
        self,
        instance: CircuitInstance,
    ) -> None:

        if instance not in self.instances:
            self.instances.append(instance)

    # ---------------------------------------------------------
    # Nets
    # ---------------------------------------------------------

    def add_net(
        self,
        net: Net,
    ) -> None:

        if net not in self.nets:
            self.nets.append(net)

    # ---------------------------------------------------------

    @property
    def instance_count(self) -> int:
        return len(self.instances)

    @property
    def net_count(self) -> int:
        return len(self.nets)

    def __repr__(self) -> str:
        return (
            f"Circuit("
            f"instances={self.instance_count}, "
            f"nets={self.net_count})"
        )