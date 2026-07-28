"""
module_repository.py

Defines the HDL ModuleRepository class.
"""

from app.hdl.models.module_model import ModuleModel


class ModuleRepository:
    """
    Stores all available HDL modules.
    """

    def __init__(self) -> None:

        self._modules: dict[str, ModuleModel] = {}

    # --------------------------------------------------
    # Module Operations
    # --------------------------------------------------

    def add_module(self, module: ModuleModel) -> None:
        """
        Add a module to the repository.
        """

        self._modules[module.name] = module

    def remove_module(self, name: str) -> bool:
        """
        Remove a module by name.
        """

        if name in self._modules:
            del self._modules[name]
            return True

        return False

    def get_module(self, name: str) -> ModuleModel | None:
        """
        Return a module by name.
        """

        return self._modules.get(name)

    def contains(self, name: str) -> bool:
        """
        Return True if the repository contains the module.
        """

        return name in self._modules

    def clear(self) -> None:
        """
        Remove all modules.
        """

        self._modules.clear()

    @property
    def modules(self) -> list[ModuleModel]:
        """
        Return all stored modules.
        """

        return list(self._modules.values())

    @property
    def module_names(self) -> list[str]:
        """
        Return all module names.
        """

        return sorted(self._modules.keys())

    def __len__(self) -> int:

        return len(self._modules)

    def __iter__(self):

        return iter(self._modules.values())

    def __str__(self) -> str:

        return (
            f"ModuleRepository("
            f"modules={len(self._modules)})"
        )