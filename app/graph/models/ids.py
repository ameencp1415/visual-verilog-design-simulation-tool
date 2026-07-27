"""
Utilities for generating unique identifiers for graph objects.
"""

from __future__ import annotations

from itertools import count


class GraphIDGenerator:
    """
    Central ID generator for graph objects.
    """

    _node_counter = count(1)
    _port_counter = count(1)
    _connection_counter = count(1)

    @classmethod
    def next_node_id(cls) -> str:
        return f"node_{next(cls._node_counter)}"

    @classmethod
    def next_port_id(cls) -> str:
        return f"port_{next(cls._port_counter)}"

    @classmethod
    def next_connection_id(cls) -> str:
        return f"connection_{next(cls._connection_counter)}"

    @classmethod
    def reset(cls) -> None:
        """
        Reset counters.

        Mainly useful during testing.
        """

        cls._node_counter = count(1)
        cls._port_counter = count(1)
        cls._connection_counter = count(1)