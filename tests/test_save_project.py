from app.core.context.application_context import (
    ApplicationContext
)

from app.storage.serialization_manager import (
    SerializationManager
)


def main():

    context = ApplicationContext()

    project = (
        context.project_manager.create_project(
            "MyDesign"
        )
    )

    context.project_manager.add_instance(
        "adder",
        "u1"
    )

    context.project_manager.add_instance(
        "adder",
        "u2"
    )

    context.project_manager.add_connection(
        "u1",
        "sum",
        "u2",
        "a"
    )

    serializer = SerializationManager()

    serializer.save_project(
        project,
        "my_design.json"
    )

    print(
        "Project saved successfully."
    )


if __name__ == "__main__":
    main()