# xaibrOS/registry/registry_resolver.py

from __future__ import annotations

from typing import Any

from xaibrOS.registry.registry_store import RegistryStore


class RegistryResolver:
    def __init__(self, store: RegistryStore) -> None:
        self.store = store

    def resolve(self, key: str) -> Any:
        return self.store.get(key)
