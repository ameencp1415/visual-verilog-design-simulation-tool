"""
Testbench Generator.

Generates a Verilog testbench for a top-level module.
"""

from __future__ import annotations

from app.circuit import Circuit


class TestbenchGenerator:
    """
    Generates a Verilog testbench.
    """

    def generate(
        self,
        circuit: Circuit,
        module_name: str = "top",
        testbench_name: str = "tb",
    ) -> str:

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
        # DUT Instantiation
        #

        lines.append(f"{module_name} dut();")
        lines.append("")

        #
        # Stimulus
        #

        lines.append("initial begin")
        lines.append("")
        lines.append("    // TODO: Apply stimulus")
        lines.append("")
        lines.append("    #100;")
        lines.append("    $finish;")
        lines.append("")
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