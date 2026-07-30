from app.circuit import CircuitValidator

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

    validator = CircuitValidator()

    report = validator.validate(circuit)

    print(report)


if __name__ == "__main__":
    main()