# xaibrOS/skills_and_operators/operator_registry.py

from __future__ import annotations

from typing import Any


class OperatorRegistry:
    def __init__(self) -> None:
        self._operators: dict[str, Any] = {}

    def register(self, name: str, operator: Any) -> None:
        self._operators[name] = operator

    def get(self, name: str) -> Any:
        if name not in self._operators:
            raise KeyError(f"Operator '{name}' is not registered.")
        return self._operators[name]

    def has(self, name: str) -> bool:
        return name in self._operators

    def all(self) -> dict[str, Any]:
        return dict(self._operators)
