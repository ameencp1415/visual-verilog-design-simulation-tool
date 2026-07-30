from app.generators.verilog_generator import (
    VerilogGenerator,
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

    generator = VerilogGenerator()

    verilog = generator.generate(circuit)

    print(verilog)


if __name__ == "__main__":
    main()