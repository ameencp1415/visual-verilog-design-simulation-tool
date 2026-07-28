"""
builtin_modules.py

Loads the built-in HDL modules with complete HDL interfaces.
"""

from app.hdl.models.module_model import ModuleModel
from app.hdl.models.port_model import PortModel, PortDirection


def create_module(name, category, ports):
    """
    Create a module and populate its ports.

    ports format:
        [
            ("A", PortDirection.INPUT),
            ("B", PortDirection.INPUT),
            ("SUM", PortDirection.OUTPUT),
        ]
    """

    module = ModuleModel(
        name=name,
        category=category,
    )

    for port_name, direction in ports:
        module.add_port(
            PortModel(
                name=port_name,
                direction=direction,
            )
        )

    return module


def load_builtin_modules(repository):

    modules = [

        # --------------------------------------------------
        # Arithmetic
        # --------------------------------------------------

        create_module(
            "Adder",
            "Arithmetic",
            [
                ("A", PortDirection.INPUT),
                ("B", PortDirection.INPUT),
                ("SUM", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "Subtractor",
            "Arithmetic",
            [
                ("A", PortDirection.INPUT),
                ("B", PortDirection.INPUT),
                ("DIFF", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "Multiplier",
            "Arithmetic",
            [
                ("A", PortDirection.INPUT),
                ("B", PortDirection.INPUT),
                ("PRODUCT", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "Divider",
            "Arithmetic",
            [
                ("DIVIDEND", PortDirection.INPUT),
                ("DIVISOR", PortDirection.INPUT),
                ("QUOTIENT", PortDirection.OUTPUT),
                ("REMAINDER", PortDirection.OUTPUT),
            ],
        ),

        # --------------------------------------------------
        # Logic
        # --------------------------------------------------

        create_module(
            "AND",
            "Logic",
            [
                ("A", PortDirection.INPUT),
                ("B", PortDirection.INPUT),
                ("Y", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "OR",
            "Logic",
            [
                ("A", PortDirection.INPUT),
                ("B", PortDirection.INPUT),
                ("Y", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "XOR",
            "Logic",
            [
                ("A", PortDirection.INPUT),
                ("B", PortDirection.INPUT),
                ("Y", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "NAND",
            "Logic",
            [
                ("A", PortDirection.INPUT),
                ("B", PortDirection.INPUT),
                ("Y", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "NOR",
            "Logic",
            [
                ("A", PortDirection.INPUT),
                ("B", PortDirection.INPUT),
                ("Y", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "XNOR",
            "Logic",
            [
                ("A", PortDirection.INPUT),
                ("B", PortDirection.INPUT),
                ("Y", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "NOT",
            "Logic",
            [
                ("A", PortDirection.INPUT),
                ("Y", PortDirection.OUTPUT),
            ],
        ),

        # --------------------------------------------------
        # Sequential
        # --------------------------------------------------

        create_module(
            "Register",
            "Sequential",
            [
                ("CLK", PortDirection.INPUT),
                ("D", PortDirection.INPUT),
                ("Q", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "D Flip-Flop",
            "Sequential",
            [
                ("CLK", PortDirection.INPUT),
                ("D", PortDirection.INPUT),
                ("Q", PortDirection.OUTPUT),
                ("Q_BAR", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "JK Flip-Flop",
            "Sequential",
            [
                ("CLK", PortDirection.INPUT),
                ("J", PortDirection.INPUT),
                ("K", PortDirection.INPUT),
                ("Q", PortDirection.OUTPUT),
                ("Q_BAR", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "Counter",
            "Sequential",
            [
                ("CLK", PortDirection.INPUT),
                ("RST", PortDirection.INPUT),
                ("COUNT", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "Shift Register",
            "Sequential",
            [
                ("CLK", PortDirection.INPUT),
                ("DIN", PortDirection.INPUT),
                ("DOUT", PortDirection.OUTPUT),
            ],
        ),

        # --------------------------------------------------
        # Memory
        # --------------------------------------------------

        create_module(
            "RAM",
            "Memory",
            [
                ("CLK", PortDirection.INPUT),
                ("ADDR", PortDirection.INPUT),
                ("DIN", PortDirection.INPUT),
                ("WE", PortDirection.INPUT),
                ("DOUT", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "ROM",
            "Memory",
            [
                ("ADDR", PortDirection.INPUT),
                ("DOUT", PortDirection.OUTPUT),
            ],
        ),

        create_module(
            "FIFO",
            "Memory",
            [
                ("CLK", PortDirection.INPUT),
                ("DIN", PortDirection.INPUT),
                ("WRITE", PortDirection.INPUT),
                ("READ", PortDirection.INPUT),
                ("DOUT", PortDirection.OUTPUT),
                ("EMPTY", PortDirection.OUTPUT),
                ("FULL", PortDirection.OUTPUT),
            ],
        ),
    ]

    for module in modules:
        repository.add_module(module)