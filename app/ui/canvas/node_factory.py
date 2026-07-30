from app.ui.canvas.node_item import NodeItem

from app.graph.models.node_model import NodeModel
from app.graph.models.port_model import PortModel
from app.graph.models.enums import PortDirection


class NodeFactory:

    @staticmethod
    def create_from_module(module):

        #
        # -----------------------------
        # Create Graph Node
        # -----------------------------
        #

        graph_node = NodeModel(
            name=module.name,
            instance_name=""
        )

        #
        # -----------------------------
        # Create Graphics Node
        # -----------------------------
        #

        node = NodeItem(module.name)

        #
        # Store Graph Node
        #

        node.graph_node = graph_node

        #
        # -----------------------------
        # Create Ports
        # -----------------------------
        #

        for port in module.ports:

            if port.direction == "input":

                graph_port = PortModel(
                    name=port.name,
                    direction=PortDirection.INPUT
                )

                graph_node.add_port(graph_port)

                gui_port = node.add_input_port(
                    port.name
                )

                gui_port.graph_port = graph_port

            elif port.direction == "output":

                graph_port = PortModel(
                    name=port.name,
                    direction=PortDirection.OUTPUT
                )

                graph_node.add_port(graph_port)

                gui_port = node.add_output_port(
                    port.name
                )

                gui_port.graph_port = graph_port

            elif port.direction == "inout":

                graph_port = PortModel(
                    name=port.name,
                    direction=PortDirection.INOUT
                )

                graph_node.add_port(graph_port)

                gui_port = node.add_input_port(
                    port.name
                )

                gui_port.graph_port = graph_port

        return node