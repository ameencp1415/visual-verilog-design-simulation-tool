from app.storage.serialization_manager import (
    SerializationManager
)


def main():

    serializer = (
        SerializationManager()
    )

    project = (
        serializer.load_project(
            "my_design.json"
        )
    )

    print(
        "\nProject:",
        project.name
    )

    print(
        "\nInstances:"
    )

    for instance in project.instances:
        print(instance)

    print(
        "\nConnections:"
    )

    for connection in project.connections:
        print(connection)


if __name__ == "__main__":
    main()