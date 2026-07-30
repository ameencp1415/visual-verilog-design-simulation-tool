"""
Simulation Runner.

Connects graph design with
Verilog generation and simulation.
"""

from pathlib import Path
import shutil

from app.translator.graph_to_circuit import (
    GraphToCircuitTranslator,
)

from app.generators.verilog_generator import (
    VerilogGenerator,
)

from app.generators.testbench_generator import (
    TestbenchGenerator,
)

from app.simulation.simulation_engine import (
    SimulationEngine,
)


class SimulationRunner:
    """
    Complete simulation pipeline.

    Flow:

    GraphModel
        |
        v
    Circuit
        |
        v
    Verilog Generation
        |
        v
    Testbench Generation
        |
        v
    Icarus Verilog
        |
        v
    GTKWave
    """

    def __init__(
        self,
        working_directory="simulation_output",
    ):

        self.directory = Path(
            working_directory
        )

        self.directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        #
        # Project root
        #

        self.project_root = Path.cwd()


    # --------------------------------------------------

    def run(
        self,
        graph_model,
    ):

        #
        # Graph -> Circuit
        #

        translator = GraphToCircuitTranslator()

        circuit = translator.translate(
            graph_model
        )


        #
        # Generate Verilog
        #

        top_code = VerilogGenerator().generate(
            circuit
        )


        tb_code = TestbenchGenerator().generate(
            circuit
        )


        top_file = (
            self.directory /
            "top.v"
        )

        tb_file = (
            self.directory /
            "tb_top.v"
        )


        top_file.write_text(
            top_code,
            encoding="utf-8",
        )


        tb_file.write_text(
            tb_code,
            encoding="utf-8",
        )


        #
        # Copy gate library
        #

        source_gate_library = (
            self.project_root
            / "assets"
            / "gate_library.v"
        )


        destination_gate_library = (
            self.directory
            / "gate_library.v"
        )


        shutil.copy(
            source_gate_library,
            destination_gate_library,
        )


        #
        # Simulation
        #

        engine = SimulationEngine(
            self.directory
        )


        compile_result = engine.compile()


        if compile_result.returncode != 0:

            return compile_result


        simulate_result = engine.simulate()


        if simulate_result.returncode != 0:

            return simulate_result


        #
        # Open GTKWave automatically
        #

        engine.open_waveform(
            "wave.vcd"
        )


        return simulate_result