"""
Graph -> Circuit Translator.

Converts the editor GraphModel into the logical Circuit model.
"""

from __future__ import annotations

from app.circuit import (
    Circuit,
    CircuitInstance,
    Endpoint,
    Net,
)


class GraphToCircuitTranslator:
    """
    Converts a GraphModel into a Circuit.
    """

    def translate(self, graph_model):

        circuit = Circuit()

        #
        # Graph Node -> CircuitInstance mapping
        #

        node_map = {}

        for node in graph_model.nodes:

            if node.module is None:
                continue

            instance = CircuitInstance(
                instance_name=node.instance_name,
                module=node.module,
                x=node.x,
                y=node.y,
            )

            circuit.add_instance(instance)

            #
            # Use the node ID instead of the NodeModel object.
            #
            node_map[node.id] = instance

        #
        # Graph Connections -> Nets
        #

        net_index = 0

        for connection in graph_model.connections:

            source_graph_port = connection.source
            destination_graph_port = connection.destination

            source_node = source_graph_port.node
            destination_node = destination_graph_port.node

            if source_node is None or destination_node is None:
                continue

            source_instance = node_map.get(source_node.id)
            destination_instance = node_map.get(destination_node.id)

            if source_instance is None or destination_instance is None:
                continue

            source_hdl_port = source_instance.get_port(
                source_graph_port.name
            )

            destination_hdl_port = destination_instance.get_port(
                destination_graph_port.name
            )

            if source_hdl_port is None or destination_hdl_port is None:
                continue

            net = Net(
                name=f"net_{net_index}"
            )

            net_index += 1

            net.add_endpoint(
                Endpoint(
                    instance=source_instance,
                    port=source_hdl_port,
                )
            )

            net.add_endpoint(
                Endpoint(
                    instance=destination_instance,
                    port=destination_hdl_port,
                )
            )

            circuit.add_net(net)

        return circuit