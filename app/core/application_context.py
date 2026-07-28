"""
application_context.py

Shared application context.
"""

from app.hdl.repository.module_repository import ModuleRepository


class ApplicationContext:
    """
    Stores shared objects used throughout the application.
    """

    def __init__(self):

        self.module_repository = ModuleRepository()

    @property
    def repository(self):
        return self.module_repository