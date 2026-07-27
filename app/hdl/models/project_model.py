from dataclasses import dataclass, field

from app.hdl.models.instance_model import InstanceModel
from app.hdl.models.connection_model import ConnectionModel


@dataclass
class ProjectModel:
    """
    Represents the complete design project.
    """

    name: str

    instances: list[InstanceModel] = field(default_factory=list)

    connections: list[ConnectionModel] = field(default_factory=list)