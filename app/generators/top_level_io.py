"""
Top-level I/O analysis.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from app.circuit import Circuit


@dataclass(slots=True)
class TopLevelIO:

    inputs: dict[str, str] = field(default_factory=dict)

    outputs: dict[str, str] = field(default_factory=dict)

    wires: dict[str, str] = field(default_factory=dict)


class TopLevelIOAnalyzer:

    def analyze(
        self,
        circuit: Circuit,
    ) -> TopLevelIO:

        result = TopLevelIO()

        #
        # Version 1
        #
        # For now every net is considered
        # an internal wire.
        #
        # In the next step we'll detect
        # floating inputs/outputs and convert
        # them into top-level ports.
        #

        for net in circuit.nets:

            result.wires[net.name] = net.name

        return result