# xaibrOS/services/service_health.py

from __future__ import annotations


class ServiceHealth:
    def __init__(self) -> None:
        self._status: dict[str, bool] = {}

    def set(self, service_name: str, is_healthy: bool) -> None:
        self._status[service_name] = is_healthy

    def get(self, service_name: str) -> bool:
        return self._status.get(service_name, False)

    def summary(self) -> dict[str, bool]:
        return dict(self._status)
