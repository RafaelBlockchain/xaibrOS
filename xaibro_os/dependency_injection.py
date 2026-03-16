# xaibrOS/xaibro_os/dependency_injection.py

from __future__ import annotations

from collections.abc import Callable
from typing import Any


class ServiceContainer:
    def __init__(self) -> None:
        self._instances: dict[str, Any] = {}
        self._factories: dict[str, Callable[[ServiceContainer], Any]] = {}
        self._singletons: set[str] = set()
        self._cache: dict[str, Any] = {}

    def register_instance(self, name: str, instance: Any) -> None:
        self._instances[name] = instance

    def register_factory(
        self,
        name: str,
        factory: Callable[[ServiceContainer], Any],
        *,
        singleton: bool = True,
    ) -> None:
        self._factories[name] = factory
        if singleton:
            self._singletons.add(name)
        else:
            self._singletons.discard(name)
            self._cache.pop(name, None)

    def resolve(self, name: str) -> Any:
        if name in self._instances:
            return self._instances[name]

        if name in self._cache:
            return self._cache[name]

        if name not in self._factories:
            raise KeyError(f"Service '{name}' is not registered.")

        instance = self._factories[name](self)

        if name in self._singletons:
            self._cache[name] = instance

        return instance

    def has(self, name: str) -> bool:
        return name in self._instances or name in self._factories or name in self._cache
