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

        lines = []

        #
        # Module Header
        #

        lines.append(f"module {module_name};")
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
        lines: list[str],
    ) -> None:

        #
        # Build lookup table:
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
        # Generate module instances
        #

        for instance in circuit.instances:

            lines.append(
                f"{instance.module.name} "
                f"{instance.instance_name} ("
            )

            port_lines = []

            for port in instance.module.ports:

                signal = port_to_net.get(
                    (
                        instance.instance_name,
                        port.name,
                    ),
                    "",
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