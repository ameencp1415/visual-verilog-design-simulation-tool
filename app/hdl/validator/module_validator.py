"""
module_validator.py

Defines validation routines for HDL modules.
"""

from app.hdl.models.module_model import ModuleModel


class ModuleValidator:
    """
    Validates HDL ModuleModel objects.
    """

    @staticmethod
    def validate(module: ModuleModel) -> list[str]:
        """
        Validate a module and return a list of errors.

        An empty list indicates the module is valid.
        """

        errors: list[str] = []

        # --------------------------------------------------
        # Module Name
        # --------------------------------------------------

        if not module.name.strip():
            errors.append("Module name cannot be empty.")

        # --------------------------------------------------
        # Duplicate Parameters
        # --------------------------------------------------

        parameter_names = set()

        for parameter in module.parameters:

            if parameter.name in parameter_names:
                errors.append(
                    f"Duplicate parameter '{parameter.name}'."
                )

            parameter_names.add(parameter.name)

        # --------------------------------------------------
        # Duplicate Ports
        # --------------------------------------------------

        port_names = set()

        for port in module.ports:

            if port.name in port_names:
                errors.append(
                    f"Duplicate port '{port.name}'."
                )

            port_names.add(port.name)

            if port.width < 1:
                errors.append(
                    f"Port '{port.name}' has an invalid width ({port.width})."
                )

        return errors

    @staticmethod
    def is_valid(module: ModuleModel) -> bool:
        """
        Return True if the module passes validation.
        """

        return len(ModuleValidator.validate(module)) == 0