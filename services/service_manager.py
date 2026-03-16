# xaibrOS/services/service_manager.py

from __future__ import annotations

from typing import Any

from xaibrOS.xaibro_os.dependency_injection import ServiceContainer


class ServiceManager:
    def __init__(self, container: ServiceContainer) -> None:
        self.container = container
        self._registered: set[str] = set()

    def register_instance(self, name: str, instance: Any) -> None:
        self.container.register_instance(name, instance)
        self._registered.add(name)

    def register_factory(self, name: str, factory, *, singleton: bool = True) -> None:
        self.container.register_factory(name, factory, singleton=singleton)
        self._registered.add(name)

    def registered(self) -> list[str]:
        return sorted(self._registered)
