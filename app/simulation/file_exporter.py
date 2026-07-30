"""
File Exporter.

Writes generated Verilog files to disk and copies
support files required for simulation.
"""

from __future__ import annotations

import shutil
from pathlib import Path


class FileExporter:
    """
    Saves generated HDL files.
    """

    def __init__(
        self,
        working_directory: str | Path,
    ) -> None:

        self.directory = Path(working_directory)

        self.directory.mkdir(
            parents=True,
            exist_ok=True,
        )

    # ---------------------------------------------------------

    def save_verilog(
        self,
        filename: str,
        source: str,
    ) -> Path:

        filepath = self.directory / filename

        filepath.write_text(
            source,
            encoding="utf-8",
        )

        return filepath

    # ---------------------------------------------------------

    def copy_gate_library(self) -> Path:
        """
        Copies the standard gate library from the
        assets folder into the generated directory.
        """

        # Project root
        project_root = Path(__file__).resolve().parents[2]

        # Source file
        source = project_root / "assets" / "gate_library.v"

        if not source.exists():
            raise FileNotFoundError(
                f"Gate library not found:\n{source}"
            )

        # Destination file
        destination = self.directory / "gate_library.v"

        shutil.copy2(
            source,
            destination,
        )

        return destination