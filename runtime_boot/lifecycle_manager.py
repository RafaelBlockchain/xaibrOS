# xaibrOS/runtime_boot/lifecycle_manager.py

from __future__ import annotations

from typing import Any


class LifecycleManager:
    def __init__(self) -> None:
        self._phase: str = "created"
        self._history: list[dict[str, Any]] = [{"phase": self._phase}]

    @property
    def phase(self) -> str:
        return self._phase

    def transition(self, phase: str, metadata: dict[str, Any] | None = None) -> None:
        self._phase = phase
        self._history.append(
            {
                "phase": phase,
                "metadata": metadata or {},
            }
        )

    def history(self) -> list[dict[str, Any]]:
        return list(self._history)
