from dataclasses import dataclass


@dataclass
class PortModel:
    """
    Represents one Verilog module port.
    """

    name: str

    direction: str

    width: int = 1

    width_expression: str | None = None

    data_type: str = "wire"

    signed: bool = False