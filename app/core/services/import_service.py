from pathlib import Path

from app.hdl.parser.verilog_parser import VerilogParser


class ImportService:
    """
    Handles importing Verilog source files and parsing them into ModuleModel objects.
    """

    def __init__(self, module_manager):
        self._module_manager = module_manager
        self._parser = VerilogParser()

    def import_verilog(self, file_path: str):
        """
        Import a Verilog file.

        Returns:
            ModuleModel
        Raises:
            Exception if parsing fails.
        """

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(file_path)

        module = self._parser.parse_file(str(path))

        self._module_manager.add_module(module)

        return module