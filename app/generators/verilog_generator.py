"""
Verilog Generator.

Generates synthesizable Verilog HDL from a Circuit.
"""

from __future__ import annotations

from app.circuit import Circuit
from app.generators.top_level_io import TopLevelIOAnalyzer


class VerilogGenerator:
    """
    Generates Verilog HDL from a Circuit.
    """

    def __init__(self) -> None:

        self._io_analyzer = TopLevelIOAnalyzer()

    # ---------------------------------------------------------

    def generate(
        self,
        circuit: Circuit,
        module_name: str = "top",
    ) -> str:

        io = self._io_analyzer.analyze(circuit)

        lines: list[str] = []

        #
        # Module Header
        #

        port_list = []

        port_list.extend(io.inputs.keys())
        port_list.extend(io.outputs.keys())

        if port_list:

            lines.append(f"module {module_name}(")

            for i, port in enumerate(port_list):

                comma = "," if i != len(port_list) - 1 else ""

                lines.append(
                    f"    {port}{comma}"
                )

            lines.append(");")

        else:

            lines.append(f"module {module_name};")

        lines.append("")

        #
        # Input declarations
        #

        for name in io.inputs.values():

            lines.append(
                f"input {name};"
            )

        if io.inputs:
            lines.append("")

        #
        # Output declarations
        #

        for name in io.outputs.values():

            lines.append(
                f"output {name};"
            )

        if io.outputs:
            lines.append("")

        #
        # Wire declarations
        #

        self._generate_wires(
            io,
            lines,
        )

        #
        # Instance declarations
        #

        self._generate_instances(
            circuit,
            io,
            lines,
        )

        lines.append("endmodule")

        return "\n".join(lines)

    # ---------------------------------------------------------

    def _generate_wires(
        self,
        io,
        lines: list[str],
    ) -> None:

        if len(io.wires) == 0:
            return

        for wire_name in io.wires.values():

            lines.append(
                f"wire {wire_name};"
            )

        lines.append("")

    # ---------------------------------------------------------

    def _generate_instances(
        self,
        circuit: Circuit,
        io,
        lines: list[str],
    ) -> None:

        #
        # Lookup:
        # (instance_name, port_name) -> net_name
        #

        port_to_net = {}

        for net in circuit.nets:

            for endpoint in net.endpoints:

                port_to_net[
                    (
                        endpoint.instance.instance_name,
                        endpoint.port_name,
                    )
                ] = net.name

        #
        # Generate instances
        #

        for instance in circuit.instances:

            lines.append(
                f"{instance.module.name} "
                f"{instance.instance_name} ("
            )

            port_lines = []

            for port in instance.module.ports:

                key = (
                    instance.instance_name,
                    port.name,
                )

                signal = port_to_net.get(key)

                #
                # Floating ports become
                # top-level ports.
                #

                if signal is None:

                    signal = (
                        f"{instance.instance_name}_{port.name}"
                    )

                port_lines.append(
                    f"    .{port.name}({signal})"
                )

            for i, line in enumerate(port_lines):

                if i != len(port_lines) - 1:

                    lines.append(line + ",")

                else:

                    lines.append(line)

            lines.append(");")
            lines.append("")
