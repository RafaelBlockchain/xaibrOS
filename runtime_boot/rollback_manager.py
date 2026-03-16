# xaibrOS/runtime_boot/rollback_manager.py

from __future__ import annotations

from typing import Any


class BootRollbackManager:
    def __init__(self) -> None:
        self._actions: list[dict[str, Any]] = []

    def register_action(self, name: str, payload: dict[str, Any] | None = None) -> None:
        self._actions.append(
            {
                "name": name,
                "payload": payload or {},
            }
        )

    def rollback_plan(self) -> list[dict[str, Any]]:
        return list(reversed(self._actions))

    def clear(self) -> None:
        self._actions.clear()
