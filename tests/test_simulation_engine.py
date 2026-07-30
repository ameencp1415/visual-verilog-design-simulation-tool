from pathlib import Path

from app.simulation.simulation_engine import (
    SimulationEngine,
)


def main():

    engine = SimulationEngine(
        Path.cwd()
    )

    print("Simulation Engine Created Successfully")


if __name__ == "__main__":
    main()