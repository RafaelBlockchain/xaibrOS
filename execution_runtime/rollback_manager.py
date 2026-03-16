# xaibrOS/execution_runtime/rollback_manager.py

from __future__ import annotations

from typing import Any


class ExecutionRollbackManager:
    def __init__(self) -> None:
        self._steps: list[dict[str, Any]] = []

    def register(self, step_name: str, payload: dict[str, Any] | None = None) -> None:
        self._steps.append({"step_name": step_name, "payload": payload or {}})

    def plan(self) -> list[dict[str, Any]]:
        return list(reversed(self._steps))

    def clear(self) -> None:
        self._steps.clear()
