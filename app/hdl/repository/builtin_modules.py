"""
builtin_modules.py

Loads the built-in HDL modules.
"""

from app.hdl.models.module_model import ModuleModel


def load_builtin_modules(repository):

    modules = [

        # Arithmetic
        ModuleModel(
            name="Adder",
            category="Arithmetic",
        ),
        ModuleModel(
            name="Subtractor",
            category="Arithmetic",
        ),
        ModuleModel(
            name="Multiplier",
            category="Arithmetic",
        ),
        ModuleModel(
            name="Divider",
            category="Arithmetic",
        ),

        # Logic
        ModuleModel(
            name="AND",
            category="Logic",
        ),
        ModuleModel(
            name="OR",
            category="Logic",
        ),
        ModuleModel(
            name="XOR",
            category="Logic",
        ),
        ModuleModel(
            name="NAND",
            category="Logic",
        ),
        
        ModuleModel(
            name="NOR",
            category="Logic",
        ),
        ModuleModel(
            name="XNOR",
            category="Logic",
        ),
        ModuleModel(
            name="NOT",
            category="Logic",
        ),

        # Sequential
        ModuleModel(
            name="Register",
            category="Sequential",
        ),
        ModuleModel(
            name="D Flip-Flop",
            category="Sequential",
        ),
        ModuleModel(
            name="JK Flip-Flop",
            category="Sequential",
        ),
        ModuleModel(
            name="Counter",
            category="Sequential",
        ),
        ModuleModel(
            name="Shift Register",
            category="Sequential",
        ),

        # Memory
        ModuleModel(
            name="RAM",
            category="Memory",
        ),
        ModuleModel(
            name="ROM",
            category="Memory",
        ),
        ModuleModel(
            name="FIFO",
            category="Memory",
        ),
        
    ]

    for module in modules:
        repository.add_module(module)