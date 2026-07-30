from app.generators.verilog_generator import (
    VerilogGenerator,
)

from app.generators.top_level_io import (
    TopLevelIOAnalyzer,
)

from app.translator.graph_to_circuit import (
    GraphToCircuitTranslator,
)

from tests.test_graph_to_circuit import (
    build_test_graph,
)


def main():

    graph = build_test_graph()

    translator = GraphToCircuitTranslator()

    circuit = translator.translate(graph)

    print("\n========== CIRCUIT ==========")

    for instance in circuit.instances:

        print(f"\nInstance: {instance.instance_name}")

        for port in instance.module.ports:

            print(
                f"  {port.name} | "
                f"{port.direction} | "
                f"{type(port.direction)}"
            )

    analyzer = TopLevelIOAnalyzer()

    io = analyzer.analyze(circuit)

    print("\n========== ANALYZER ==========")

    print("Inputs :", io.inputs)
    print("Outputs:", io.outputs)
    print("Wires  :", io.wires)

    generator = VerilogGenerator()

    verilog = generator.generate(circuit)

    print("\n========== GENERATED VERILOG ==========\n")

    print(verilog)


if __name__ == "__main__":
    main()