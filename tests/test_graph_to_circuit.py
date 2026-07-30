from app.graph.models.connection_model import ConnectionModel
from app.graph.models.graph_model import GraphModel
from app.graph.models.node_model import NodeModel
from app.graph.models.port_model import (
    PortModel as GraphPortModel,
)
from app.graph.models.enums import PortDirection

from app.hdl.models.module_model import ModuleModel
from app.hdl.models.port_model import (
    PortModel as HDLPortModel,
    PortDirection as HDLDirection,
)

from app.translator.graph_to_circuit import (
    GraphToCircuitTranslator,
)


def build_test_graph():

    graph = GraphModel()

    #
    # HDL modules
    #

    and_module = ModuleModel(name="AND")
    and_module.ports = [
        HDLPortModel("A", HDLDirection.INPUT),
        HDLPortModel("B", HDLDirection.INPUT),
        HDLPortModel("Y", HDLDirection.OUTPUT),
    ]

    or_module = ModuleModel(name="OR")
    or_module.ports = [
        HDLPortModel("A", HDLDirection.INPUT),
        HDLPortModel("B", HDLDirection.INPUT),
        HDLPortModel("Y", HDLDirection.OUTPUT),
    ]

    #
    # Nodes
    #

    n1 = NodeModel(
        name="AND",
        instance_name="u1",
        module=and_module,
    )

    n2 = NodeModel(
        name="OR",
        instance_name="u2",
        module=or_module,
    )

    #
    # Ports
    #

    p1 = GraphPortModel(
        "Y",
        PortDirection.OUTPUT,
    )

    p2 = GraphPortModel(
        "A",
        PortDirection.INPUT,
    )

    p1.node = n1
    p2.node = n2

    n1.add_port(p1)
    n2.add_port(p2)

    graph.add_node(n1)
    graph.add_node(n2)

    #
    # Connection
    #

    connection = ConnectionModel(
        p1,
        p2,
    )

    graph.add_connection(connection)

    return graph


def main():

    graph = build_test_graph()

    translator = GraphToCircuitTranslator()

    circuit = translator.translate(graph)

    print(circuit)

    print()

    print("Instances")

    for instance in circuit.instances:
        print(instance)

    print()

    print("Nets")

    for net in circuit.nets:

        print(net)

        for endpoint in net.endpoints:
            print("   ", endpoint)


if __name__ == "__main__":
    main()