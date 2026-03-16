# xaibrOS/runtime_boot/health_gate.py

from __future__ import annotations

from typing import Any


class HealthGate:
    def __init__(self) -> None:
        self._checks: dict[str, bool] = {}

    def register_check(self, name: str, initial_status: bool = True) -> None:
        self._checks[name] = initial_status

    def set_status(self, name: str, status: bool) -> None:
        if name not in self._checks:
            self._checks[name] = status
            return
        self._checks[name] = status

    def is_healthy(self) -> bool:
        return all(self._checks.values()) if self._checks else True

    def summary(self) -> dict[str, Any]:
        return {
            "healthy": self.is_healthy(),
            "checks": dict(self._checks),
        }
