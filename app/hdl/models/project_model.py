"""
project_model.py

Defines the HDL ProjectModel class.
"""

from dataclasses import dataclass, field

from app.hdl.models.instance_model import InstanceModel
from app.hdl.models.module_model import ModuleModel
from app.hdl.models.net_model import NetModel


@dataclass(slots=True)
class ProjectModel:
    """
    Represents an entire HDL project.
    """

    name: str = "Untitled Project"

    modules: list[ModuleModel] = field(default_factory=list)

    instances: list[InstanceModel] = field(default_factory=list)

    nets: list[NetModel] = field(default_factory=list)

    documentation: str = ""

    # --------------------------------------------------
    # Module Operations
    # --------------------------------------------------

    def add_module(self, module: ModuleModel) -> None:
        self.modules.append(module)

    def remove_module(self, name: str) -> bool:

        for module in self.modules:

            if module.name == name:
                self.modules.remove(module)
                return True

        return False

    def get_module(self, name: str) -> ModuleModel | None:

        for module in self.modules:

            if module.name == name:
                return module

        return None

    # --------------------------------------------------
    # Instance Operations
    # --------------------------------------------------

    def add_instance(self, instance: InstanceModel) -> None:
        self.instances.append(instance)

    def remove_instance(self, name: str) -> bool:

        for instance in self.instances:

            if instance.name == name:
                self.instances.remove(instance)
                return True

        return False

    def get_instance(self, name: str) -> InstanceModel | None:

        for instance in self.instances:

            if instance.name == name:
                return instance

        return None

    # --------------------------------------------------
    # Net Operations
    # --------------------------------------------------

    def add_net(self, net: NetModel) -> None:
        self.nets.append(net)

    def remove_net(self, name: str) -> bool:

        for net in self.nets:

            if net.name == name:
                self.nets.remove(net)
                return True

        return False

    def get_net(self, name: str) -> NetModel | None:

        for net in self.nets:

            if net.name == name:
                return net

        return None

    def clear(self) -> None:
        """
        Remove all project contents.
        """

        self.modules.clear()
        self.instances.clear()
        self.nets.clear()

    def __str__(self) -> str:

        return (
            f"Project("
            f"name='{self.name}', "
            f"modules={len(self.modules)}, "
            f"instances={len(self.instances)}, "
            f"nets={len(self.nets)})"
        )