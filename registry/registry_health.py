# xaibrOS/registry/registry_health.py

from __future__ import annotations


class RegistryHealth:
    def __init__(self) -> None:
        self._healthy = True

    def set_healthy(self, value: bool) -> None:
        self._healthy = value

    def is_healthy(self) -> bool:
        return self._healthy
