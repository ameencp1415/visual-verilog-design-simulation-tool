from pathlib import Path

from app.simulation.simulation_engine import (
    SimulationEngine,
)


def main():

    engine = SimulationEngine(
        Path("generated")
    )

    print("Compiling...\n")

    result = engine.compile()

    print("Return Code :", result.returncode)
    print("\nSTDOUT")
    print(result.stdout)

    print("\nSTDERR")
    print(result.stderr)

    if result.returncode != 0:
        print("\nCompilation Failed")
        return

    print("\nCompilation Successful")

    print("\nRunning Simulation...\n")

    result = engine.simulate()

    print("Return Code :", result.returncode)

    print("\nSTDOUT")
    print(result.stdout)

    print("\nSTDERR")
    print(result.stderr)

    if result.returncode != 0:
        print("\nSimulation Failed")
        return

    print("\nSimulation Successful")

    print("\nOpening GTKWave...")

    engine.open_waveform()


if __name__ == "__main__":
    main()