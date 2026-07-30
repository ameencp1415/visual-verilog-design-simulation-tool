"""
Simulation Engine.

Handles Verilog compilation and simulation using
Icarus Verilog.
"""

from __future__ import annotations

from pathlib import Path
import subprocess


class SimulationEngine:
    """
    Runs Verilog simulations.
    """

    def __init__(
        self,
        working_directory: str | Path,
    ) -> None:

        self.working_directory = Path(
            working_directory
        )

    # ---------------------------------------------------------

    def compile(
        self,
        top_file: str = "top.v",
        testbench_file: str = "tb_top.v",
        gate_library_file: str = "gate_library.v",
    ) -> subprocess.CompletedProcess:

        return subprocess.run(

            [
                "iverilog",
                "-o",
                "simulation.out",
                gate_library_file,
                top_file,
                testbench_file,
            ],

            cwd=self.working_directory,

            capture_output=True,

            text=True,
        )

    # ---------------------------------------------------------

    def simulate(
        self,
    ) -> subprocess.CompletedProcess:

        return subprocess.run(

            [
                "vvp",
                "simulation.out",
            ],

            cwd=self.working_directory,

            capture_output=True,

            text=True,
        )

    # ---------------------------------------------------------

    def open_waveform(
        self,
        waveform_file: str = "wave.vcd",
    ) -> subprocess.Popen:

        return subprocess.Popen(

            [
                "gtkwave",
                waveform_file,
            ],

            cwd=self.working_directory,
        )