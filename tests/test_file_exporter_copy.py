from app.simulation.file_exporter import FileExporter


def main():

    exporter = FileExporter("generated")

    exporter.copy_gate_library()

    print("Gate library copied successfully.")


if __name__ == "__main__":
    main()