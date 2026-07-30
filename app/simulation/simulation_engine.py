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
        working_directory: str,
    ) -> None:

        self.working_directory = Path(
            working_directory
        )

    # ---------------------------------------------------------

    def compile(
        self,
        top_file: str,
        testbench_file: str,
    ) -> subprocess.CompletedProcess:

        return subprocess.run(

            [
                "iverilog",
                "-o",
                "simulation.out",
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