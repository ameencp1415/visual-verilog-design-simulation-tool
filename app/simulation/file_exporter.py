"""
File Exporter.

Writes generated Verilog files to disk.
"""

from __future__ import annotations

from pathlib import Path


class FileExporter:
    """
    Saves generated HDL files.
    """

    def __init__(
        self,
        working_directory: str | Path,
    ) -> None:

        self.directory = Path(
            working_directory
        )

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