from dataclasses import dataclass


@dataclass
class InstanceModel:
    """
    Represents a module instance placed in the design.
    """

    id: str
    module_name: str
    instance_name: str

    x: float = 0.0
    y: float = 0.0