# xaibrOS/registry/registry_index.py

from __future__ import annotations


class RegistryIndex:
    def __init__(self) -> None:
        self._keys: set[str] = set()

    def add(self, key: str) -> None:
        self._keys.add(key)

    def remove(self, key: str) -> None:
        self._keys.discard(key)

    def all(self) -> list[str]:
        return sorted(self._keys)
