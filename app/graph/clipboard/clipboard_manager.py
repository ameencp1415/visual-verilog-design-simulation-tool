"""
clipboard_manager.py

Graph clipboard manager.
"""

from __future__ import annotations

from copy import deepcopy

from app.graph.models.node_model import NodeModel


class ClipboardManager:

    def __init__(self):

        self._nodes: list[NodeModel] = []

    # --------------------------------------------------

    def clear(self):

        self._nodes.clear()

    def is_empty(self):

        return len(self._nodes) == 0

    # --------------------------------------------------

    def copy_nodes(self, nodes: list[NodeModel]):

        self.clear()

        self._nodes = deepcopy(nodes)

    # --------------------------------------------------

    def paste_nodes(self) -> list[NodeModel]:

        pasted = []

        for node in self._nodes:

            new_node = NodeModel(
                name=node.name,
                x=node.x,
                y=node.y,
                module=node.module,
                enabled=node.enabled,
            )

            new_node.selected = False

            for port in deepcopy(node.ports):
                new_node.add_port(port)

            pasted.append(new_node)

        return pasted

    # --------------------------------------------------

    @property
    def count(self):

        return len(self._nodes)