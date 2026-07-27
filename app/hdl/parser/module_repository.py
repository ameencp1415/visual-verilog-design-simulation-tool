from app.hdl.models.module_model import ModuleModel


class ModuleRepository:

    def __init__(self):
        self.modules = {}

    def add_module(
        self,
        module: ModuleModel
    ):
        self.modules[module.name] = module

    def get_module(
        self,
        module_name: str
    ):
        return self.modules.get(
            module_name
        )

    def get_all_modules(
        self
    ):
        return list(
            self.modules.values()
        )