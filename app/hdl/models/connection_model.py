from dataclasses import dataclass


@dataclass
class ConnectionModel:
    """
    Represents one logical connection
    between two ports.
    """

    source_instance: str

    source_port: str

    target_instance: str

    target_port: str