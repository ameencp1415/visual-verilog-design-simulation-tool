"""
Testbench Generator.

Generates a Verilog testbench for a top-level module.
"""

from __future__ import annotations

from app.circuit import Circuit
from app.generators.top_level_io import TopLevelIOAnalyzer


class TestbenchGenerator:
    """
    Generates a Verilog testbench.
    """

    def __init__(self) -> None:

        self._io_analyzer = TopLevelIOAnalyzer()

    # ---------------------------------------------------------

    def generate(
        self,
        circuit: Circuit,
        module_name: str = "top",
        testbench_name: str = "tb",
    ) -> str:

        io = self._io_analyzer.analyze(circuit)

        lines = []

        #
        # Header
        #

        lines.append("`timescale 1ns/1ps")
        lines.append("")

        #
        # Testbench Module
        #

        lines.append(f"module {testbench_name};")
        lines.append("")

        #
        # Inputs
        #

        for signal in io.inputs.values():
            lines.append(f"reg {signal};")

        if io.inputs:
            lines.append("")

        #
        # Outputs
        #

        for signal in io.outputs.values():
            lines.append(f"wire {signal};")

        if io.outputs:
            lines.append("")

        #
        # DUT
        #

        lines.append(f"{module_name} dut (")

        port_lines = []

        for signal in io.inputs.values():
            port_lines.append(f"    .{signal}({signal})")

        for signal in io.outputs.values():
            port_lines.append(f"    .{signal}({signal})")

        for i, line in enumerate(port_lines):

            if i != len(port_lines) - 1:
                lines.append(line + ",")
            else:
                lines.append(line)

        lines.append(");")
        lines.append("")

        #
        # Stimulus
        #

        lines.append("initial begin")

        for signal in io.inputs.values():
            lines.append(f"    {signal} = 0;")

        lines.append("")
        lines.append("    #10;")

        for signal in io.inputs.values():
            lines.append(f"    {signal} = 1;")
            lines.append("    #10;")

        lines.append("")
        lines.append("    #20;")
        lines.append("    $finish;")
        lines.append("end")
        lines.append("")

        #
        # Waveform Dump
        #

        lines.append("initial begin")
        lines.append('    $dumpfile("wave.vcd");')
        lines.append("    $dumpvars(0, dut);")
        lines.append("end")
        lines.append("")

        lines.append("endmodule")

        return "\n".join(lines)