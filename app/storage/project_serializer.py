from app.hdl.models.project_model import ProjectModel
from app.hdl.models.instance_model import InstanceModel
from app.hdl.models.connection_model import ConnectionModel


class ProjectSerializer:

    @staticmethod
    def to_dict(project: ProjectModel) -> dict:

        return {
            "name": project.name,

            "instances": [
                {
                    "id": instance.id,
                    "module_name": instance.module_name,
                    "instance_name": instance.instance_name,
                    "x": instance.x,
                    "y": instance.y
                }
                for instance in project.instances
            ],

            "connections": [
                {
                    "source_instance": connection.source_instance,
                    "source_port": connection.source_port,
                    "target_instance": connection.target_instance,
                    "target_port": connection.target_port
                }
                for connection in project.connections
            ]
        }

    @staticmethod
    def from_dict(data: dict) -> ProjectModel:

        project = ProjectModel(
            name=data["name"]
        )

        for instance_data in data["instances"]:

            instance = InstanceModel(
                id=instance_data["id"],
                module_name=instance_data["module_name"],
                instance_name=instance_data["instance_name"],
                x=instance_data["x"],
                y=instance_data["y"]
            )

            project.instances.append(
                instance
            )

        for connection_data in data["connections"]:

            connection = ConnectionModel(
                source_instance=connection_data["source_instance"],
                source_port=connection_data["source_port"],
                target_instance=connection_data["target_instance"],
                target_port=connection_data["target_port"]
            )

            project.connections.append(
                connection
            )

        return project