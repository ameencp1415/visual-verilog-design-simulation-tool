import json

from app.storage.project_serializer import (
    ProjectSerializer
)


class SerializationManager:

    def save_project(
        self,
        project,
        filepath
    ):

        data = ProjectSerializer.to_dict(
            project
        )

        with open(
            filepath,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

    def load_project(
        self,
        filepath
    ):

        with open(
            filepath,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(
                file
            )

        return (
            ProjectSerializer.from_dict(
                data
            )
        )