"""
Top-level I/O analysis.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from app.circuit import Circuit
from app.hdl.models.port_model import PortDirection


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
        # Internal wires
        #

        for net in circuit.nets:
            result.wires[net.name] = net.name

        #
        # Floating ports
        #

        for instance in circuit.instances:

            for port in instance.module.ports:

                connected = False

                for net in circuit.nets:

                    for endpoint in net.endpoints:

                        if (
                            endpoint.instance.instance_name
                            == instance.instance_name
                            and
                            endpoint.port_name
                            == port.name
                        ):
                            connected = True
                            break

                    if connected:
                        break

                if connected:
                    continue

                signal = (
                    f"{instance.instance_name}_{port.name}"
                )

                if port.direction == PortDirection.INPUT:

                    result.inputs[signal] = signal

                elif port.direction == PortDirection.OUTPUT:

                    result.outputs[signal] = signal

        return result