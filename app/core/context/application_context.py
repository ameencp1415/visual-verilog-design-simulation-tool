from app.core.managers.module_manager import ModuleManager
from app.core.managers.project_manager import ProjectManager
from app.core.services.import_service import ImportService
from app.hdl.parser.module_repository import ModuleRepository


class ApplicationContext:

    def __init__(self):

        repository = ModuleRepository()

        self.module_manager = ModuleManager(repository)

        self.project_manager = ProjectManager()

        self.import_service = ImportService(
            self.module_manager
        )