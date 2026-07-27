from app.ui.canvas.node_item import (
    NodeItem
)


class NodeFactory:

    @staticmethod
    def create_from_module(
        module
    ):

        node = NodeItem(
            module.name
        )

        for port in module.ports:

            if port.direction == "input":

                node.add_input_port(
                    port.name
                )

            elif port.direction == "output":

                node.add_output_port(
                    port.name
                )

        return node