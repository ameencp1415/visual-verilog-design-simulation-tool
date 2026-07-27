from app.hdl.models.project_model import ProjectModel
from app.hdl.models.instance_model import InstanceModel
from app.hdl.models.connection_model import ConnectionModel


class ProjectManager:

    def __init__(self):
        self._project = None

    def create_project(self, name: str) -> ProjectModel:
        self._project = ProjectModel(name=name)
        return self._project

    def get_project(self) -> ProjectModel:
        return self._project

    def add_instance(
        self,
        module_name: str,
        instance_name: str,
        x: float = 0,
        y: float = 0
    ) -> InstanceModel:

        instance = InstanceModel(
            id=f"node_{len(self._project.instances) + 1}",
            module_name=module_name,
            instance_name=instance_name,
            x=x,
            y=y
        )

        self._project.instances.append(instance)

        return instance

    def add_connection(
        self,
        source_instance: str,
        source_port: str,
        target_instance: str,
        target_port: str
    ) -> ConnectionModel:

        connection = ConnectionModel(
            source_instance=source_instance,
            source_port=source_port,
            target_instance=target_instance,
            target_port=target_port
        )

        self._project.connections.append(connection)

        return connection