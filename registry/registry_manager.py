# xaibrOS/registry/registry_manager.py

from __future__ import annotations

from typing import Any

from xaibrOS.registry.registry_store import RegistryStore


class RegistryManager:
    def __init__(self, store: RegistryStore | None = None) -> None:
        self.store = store or RegistryStore()

    def register(self, key: str, value: Any) -> None:
        self.store.set(key, value)

    def resolve(self, key: str) -> Any:
        return self.store.get(key)

    def snapshot(self) -> dict[str, Any]:
        return self.store.snapshot()
