from app.generators.testbench_generator import (
    TestbenchGenerator,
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

    generator = TestbenchGenerator()

    tb = generator.generate(circuit)

    print(tb)


if __name__ == "__main__":
    main()