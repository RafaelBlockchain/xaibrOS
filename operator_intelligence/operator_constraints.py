# xaibrOS/operator_intelligence/operator_constraints.py

from __future__ import annotations

from typing import Any


class OperatorConstraints:
    def __init__(self) -> None:
        self._constraints: dict[str, dict[str, Any]] = {}

    def set(self, operator_name: str, constraints: dict[str, Any]) -> None:
        self._constraints[operator_name] = dict(constraints)

    def get(self, operator_name: str) -> dict[str, Any]:
        return dict(self._constraints.get(operator_name, {}))
