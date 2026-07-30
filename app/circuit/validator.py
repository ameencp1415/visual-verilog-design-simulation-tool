"""
Circuit Validator.
"""

from __future__ import annotations

from app.circuit.validation_report import ValidationReport
from app.hdl.models.port_model import PortDirection


class CircuitValidator:
    """
    Performs validation on a logical circuit.
    """

    def validate(
        self,
        circuit,
    ) -> ValidationReport:

        report = ValidationReport()

        #
        # Basic checks
        #

        self._validate_empty_circuit(
            circuit,
            report,
        )

        #
        # Duplicate instance names
        #

        self._validate_duplicate_instances(
            circuit,
            report,
        )

        #
        # Net validation
        #

        self._validate_nets(
            circuit,
            report,
        )

        return report

    # ---------------------------------------------------------

    def _validate_empty_circuit(
        self,
        circuit,
        report: ValidationReport,
    ) -> None:

        if circuit.instance_count == 0:

            report.add_error(
                "Circuit contains no module instances."
            )

        if circuit.net_count == 0:

            report.add_warning(
                "Circuit contains no connections."
            )

    # ---------------------------------------------------------

    def _validate_duplicate_instances(
        self,
        circuit,
        report: ValidationReport,
    ) -> None:

        seen = set()

        for instance in circuit.instances:

            if instance.instance_name in seen:

                report.add_error(
                    f"Duplicate instance name: "
                    f"{instance.instance_name}"
                )

            else:

                seen.add(
                    instance.instance_name
                )

    # ---------------------------------------------------------

    def _validate_nets(
        self,
        circuit,
        report: ValidationReport,
    ) -> None:

        for net in circuit.nets:

            outputs = 0
            inputs = 0

            for endpoint in net.endpoints:

                if endpoint.direction == PortDirection.OUTPUT:

                    outputs += 1

                elif endpoint.direction == PortDirection.INPUT:

                    inputs += 1

            #
            # Output -> Output
            #

            if outputs > 1:

                report.add_error(
                    f"{net.name}: multiple output drivers."
                )

            #
            # Input -> Input
            #

            if outputs == 0 and inputs > 1:

                report.add_error(
                    f"{net.name}: input connected to input."
                )

            #
            # Floating output
            #

            if outputs == 1 and inputs == 0:

                report.add_warning(
                    f"{net.name}: output drives no inputs."
                )