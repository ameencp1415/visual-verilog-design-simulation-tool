from dataclasses import dataclass
from typing import Optional


@dataclass
class CircuitPort:
    """
    Represents one port on a circuit node.
    """

    name: str
    direction: str        # input / output / inout
    width: int = 1

    node_id: Optional[str] = None

    net_id: Optional[str] = None

    def is_input(self) -> bool:
        return self.direction == "input"

    def is_output(self) -> bool:
        return self.direction == "output"

    def is_inout(self) -> bool:
        return self.direction == "inout"