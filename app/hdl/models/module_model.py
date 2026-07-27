from dataclasses import dataclass, field

from app.hdl.models.parameter_model import ParameterModel
from app.hdl.models.port_model import PortModel


@dataclass
class ModuleModel:
    """
    Represents a Verilog module.
    """

    name: str

    parameters: list[ParameterModel] = field(
        default_factory=list
    )

    ports: list[PortModel] = field(
        default_factory=list
    )

    source_file: str = ""

    language: str = "Verilog"

    def add_port(self, port: PortModel):

        self.ports.append(port)

    def add_parameter(self, parameter: ParameterModel):

        self.parameters.append(parameter)