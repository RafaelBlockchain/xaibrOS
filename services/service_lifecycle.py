# xaibrOS/services/service_lifecycle.py

from __future__ import annotations

from typing import Any


class ServiceLifecycle:
    def __init__(self) -> None:
        self._states: dict[str, str] = {}

    def set_state(self, service_name: str, state: str) -> None:
        self._states[service_name] = state

    def get_state(self, service_name: str) -> str | None:
        return self._states.get(service_name)

    def snapshot(self) -> dict[str, str]:
        return dict(self._states)
