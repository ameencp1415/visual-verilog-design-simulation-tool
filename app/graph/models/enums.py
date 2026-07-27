"""
Enumerations used throughout the Graph Engine.
"""

from enum import Enum, auto


class PortDirection(Enum):
    """Direction of a graph port."""

    INPUT = auto()
    OUTPUT = auto()
    INOUT = auto()


class ConnectionState(Enum):
    """State of a graphical connection."""

    NORMAL = auto()
    SELECTED = auto()
    HOVER = auto()
    INVALID = auto()


class NodeState(Enum):
    """Visual state of a node."""

    NORMAL = auto()
    SELECTED = auto()
    HOVER = auto()
    DISABLED = auto()


class PortState(Enum):
    """Visual state of a port."""

    NORMAL = auto()
    HOVER = auto()
    CONNECTED = auto()
    DISABLED = auto()