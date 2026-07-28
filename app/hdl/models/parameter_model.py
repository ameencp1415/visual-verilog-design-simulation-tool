"""
parameter_model.py

Defines the HDL ParameterModel class.
"""

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class ParameterModel:
    """
    Represents a Verilog module parameter.

    Example:
        parameter WIDTH = 8;
    """

    name: str
    value: Any
    data_type: str = "integer"
    description: str = ""

    def __str__(self) -> str:
        """Return a Verilog-style parameter declaration."""

        return (
            f"parameter "
            f"{self.data_type} "
            f"{self.name} = {self.value}"
        )