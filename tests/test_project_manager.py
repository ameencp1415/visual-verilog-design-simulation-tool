from app.core.context.application_context import ApplicationContext


def main():

    context = ApplicationContext()

    context.project_manager.create_project(
        "MyDesign"
    )

    context.project_manager.add_instance(
        module_name="adder",
        instance_name="u1"
    )

    context.project_manager.add_instance(
        module_name="adder",
        instance_name="u2"
    )

    context.project_manager.add_connection(
        source_instance="u1",
        source_port="sum",
        target_instance="u2",
        target_port="a"
    )

    project = context.project_manager.get_project()

    print("\nProject:", project.name)

    print("\nInstances:")
    for instance in project.instances:
        print(instance)

    print("\nConnections:")
    for connection in project.connections:
        print(connection)


if __name__ == "__main__":
    main()