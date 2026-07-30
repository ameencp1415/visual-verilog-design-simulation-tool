"""
Logical electrical net.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .endpoint import Endpoint


@dataclass(slots=True)
class Net:
    """
    One electrical connection joining endpoints.
    """

    name: str

    endpoints: list[Endpoint] = field(default_factory=list)

    def add_endpoint(
        self,
        endpoint: Endpoint,
    ) -> None:

        if endpoint not in self.endpoints:
            self.endpoints.append(endpoint)

    @property
    def endpoint_count(self) -> int:
        return len(self.endpoints)

    def __repr__(self) -> str:
        return (
            f"Net("
            f"{self.name}, "
            f"{self.endpoint_count} endpoints)"
        )