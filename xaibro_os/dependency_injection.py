# xaibrOS/xaibro_os/dependency_injection.py

from __future__ import annotations

from typing import Any


class ServiceContainer:
    def __init__(self) -> None:
        self._services: dict[str, Any] = {}
        self._factories: dict[str, Any] = {}
        self._singletons: dict[str, Any] = {}

    def register_instance(self, name: str, instance: Any) -> None:
        self._services[name] = instance

    def register_factory(self, name: str, factory: Any, *, singleton: bool = True) -> None:
        self._factories[name] = factory
        if not singleton and name in self._singletons:
            del self._singletons[name]

    def resolve(self, name: str) -> Any:
        if name in self._services:
            return self._services[name]

        if name in self._singletons:
            return self._singletons[name]

        if name not in self._factories:
            raise KeyError(f"Service '{name}' is not registered.")

        instance = self._factories[name](self)
        self._singletons[name] = instance
        return instance

    def has(self, name: str) -> bool:
        return name in self._services or name in self._factories or name in self._singletons
