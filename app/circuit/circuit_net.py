from dataclasses import dataclass, field


@dataclass
class CircuitNet:
    """
    Represents one electrical net.
    """

    id: str

    name: str

    drivers: list = field(default_factory=list)

    loads: list = field(default_factory=list)