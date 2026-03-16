# xaibrOS/execution_runtime/operator_sandbox.py

from __future__ import annotations

from typing import Any


class OperatorSandbox:
    def __init__(self) -> None:
        self._allowed_operators: set[str] = set()

    def allow(self, operator_name: str) -> None:
        self._allowed_operators.add(operator_name)

    def is_allowed(self, operator_name: str) -> bool:
        return operator_name in self._allowed_operators

    def execute(self, operator_name: str, payload: dict[str, Any]) -> dict[str, Any]:
        if not self.is_allowed(operator_name):
            raise PermissionError(f"Operator '{operator_name}' is not allowed.")
        return {"operator": operator_name, "payload": payload, "status": "executed"}
