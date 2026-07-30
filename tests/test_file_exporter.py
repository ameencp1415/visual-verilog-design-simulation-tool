from pathlib import Path

from app.generators.verilog_generator import (
    VerilogGenerator,
)

from app.generators.testbench_generator import (
    TestbenchGenerator,
)

from app.translator.graph_to_circuit import (
    GraphToCircuitTranslator,
)

from app.simulation.file_exporter import (
    FileExporter,
)

from tests.test_graph_to_circuit import (
    build_test_graph,
)


def main():

    graph = build_test_graph()

    translator = GraphToCircuitTranslator()

    circuit = translator.translate(graph)

    verilog = VerilogGenerator().generate(circuit)

    testbench = TestbenchGenerator().generate(circuit)

    exporter = FileExporter(
        Path.cwd() / "generated"
    )

    top_path = exporter.save_verilog(
        "top.v",
        verilog,
    )

    tb_path = exporter.save_verilog(
        "tb_top.v",
        testbench,
    )

    print("Generated Files")
    print("----------------")

    print(top_path)

    print(tb_path)


if __name__ == "__main__":
    main()