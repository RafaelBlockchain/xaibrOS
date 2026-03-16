# xaibrOS/skills_and_operators/capability_catalog.py

from __future__ import annotations


class CapabilityCatalog:
    def __init__(self) -> None:
        self._capabilities: dict[str, set[str]] = {}

    def add(self, operator_name: str, capability: str) -> None:
        self._capabilities.setdefault(operator_name, set()).add(capability)

    def list_for(self, operator_name: str) -> list[str]:
        return sorted(self._capabilities.get(operator_name, set()))
