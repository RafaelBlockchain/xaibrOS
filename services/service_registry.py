# xaibrOS/services/service_registry.py

from __future__ import annotations


class ServiceRegistry:
    def __init__(self) -> None:
        self._services: dict[str, str] = {}

    def register(self, service_name: str, implementation_name: str) -> None:
        self._services[service_name] = implementation_name

    def resolve(self, service_name: str) -> str | None:
        return self._services.get(service_name)

    def snapshot(self) -> dict[str, str]:
        return dict(self._services)
