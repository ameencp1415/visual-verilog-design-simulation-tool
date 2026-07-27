from app.hdl.parser.module_repository import ModuleRepository
from app.hdl.models.module_model import ModuleModel


class ModuleManager:
    """
    Manages all imported Verilog modules.
    """

    def __init__(self, repository=None):

        if repository is None:
            repository = ModuleRepository()

        self._repository = repository

    def add_module(self, module: ModuleModel):

        self._repository.add_module(module)

    def get_module(self, name: str):

        return self._repository.get_module(name)

    def get_all_modules(self):

        return self._repository.get_all_modules()

    def contains(self, name: str):

        return self.get_module(name) is not None

    def remove_module(self, name: str):

        if name in self._repository.modules:
            del self._repository.modules[name]

    def clear(self):

        self._repository.modules.clear()

    @property
    def repository(self):

        return self._repository