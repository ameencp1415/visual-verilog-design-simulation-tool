import re

from app.hdl.models.module_model import ModuleModel
from app.hdl.models.parameter_model import ParameterModel
from app.hdl.models.port_model import PortModel


class VerilogParser:
    """
    Verilog Module Header Parser

    Supports

    - ANSI style module declaration
    - Parameters
    - input/output/inout
    - wire/reg/logic
    - symbolic widths
    - numeric widths

    Does NOT yet parse
    - instances
    - always blocks
    - assign statements
    """

    # ---------------------------------------------------------

    def parse_file(self, filename):

        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()

        text = self._remove_comments(text)

        module = self._parse_module(text)

        module.source_file = filename

        return module

    # ---------------------------------------------------------

    def _remove_comments(self, text):

        text = re.sub(
            r"//.*",
            "",
            text
        )

        text = re.sub(
            r"/\*.*?\*/",
            "",
            text,
            flags=re.S
        )

        return text

    # ---------------------------------------------------------

    def _parse_module(self, text):

        module_match = re.search(
            r"\bmodule\s+(\w+)",
            text
        )

        if module_match is None:
            raise ValueError(
                "No module declaration found."
            )

        module = ModuleModel(
            name=module_match.group(1)
        )

        self._parse_parameters(
            text,
            module
        )

        self._parse_ports(
            text,
            module
        )

        return module

    # ---------------------------------------------------------

    def _parse_parameters(
        self,
        text,
        module
    ):

        pattern = re.compile(

            r"parameter\s+(\w+)\s*=\s*([^,\n\)]+)"

        )

        for match in pattern.finditer(text):

            module.add_parameter(

                ParameterModel(

                    name=match.group(1),

                    value=match.group(2).strip()

                )

            )

    # ---------------------------------------------------------

    def _parse_ports(
        self,
        text,
        module
    ):

        port_pattern = re.compile(

            r"\b(input|output|inout)"
            r"\s*"
            r"(wire|reg|logic)?"
            r"\s*"
            r"(signed)?"
            r"\s*"
            r"(?:\[(.*?)\])?"
            r"\s*"
            r"([A-Za-z_][A-Za-z0-9_]*)",

            re.MULTILINE

        )

        for match in port_pattern.finditer(text):

            direction = match.group(1)

            datatype = match.group(2)

            signed = match.group(3) is not None

            width_expr = match.group(4)

            name = match.group(5)

            width = self._calculate_width(
                width_expr
            )

            module.add_port(

                PortModel(

                    name=name,

                    direction=direction,

                    width=width,

                    width_expression=width_expr,

                    data_type=datatype or "wire",

                    signed=signed

                )

            )

    # ---------------------------------------------------------

    def _calculate_width(
        self,
        expression
    ):

        if expression is None:

            return 1

        expression = expression.strip()

        numeric = re.match(

            r"(\d+)\s*:\s*(\d+)",

            expression

        )

        if numeric:

            msb = int(
                numeric.group(1)
            )

            lsb = int(
                numeric.group(2)
            )

            return abs(msb - lsb) + 1

        return 1