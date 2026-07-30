from dataclasses import dataclass


@dataclass
class CircuitConnection:
    """
    One wire between two ports.
    """

    id: str

    source_node: str

    source_port: str

    target_node: str

    target_port: str

    net_id: str | None = None