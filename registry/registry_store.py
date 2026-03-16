# xaibrOS/registry/registry_store.py

from __future__ import annotations

from copy import deepcopy
from typing import Any


class RegistryStore:
    def __init__(self) -> None:
        self._data: dict[str, Any] = {}

    def set(self, key: str, value: Any) -> None:
        self._data[key] = deepcopy(value)

    def get(self, key: str, default: Any = None) -> Any:
        return deepcopy(self._data.get(key, default))

    def delete(self, key: str) -> None:
        self._data.pop(key, None)

    def snapshot(self) -> dict[str, Any]:
        return deepcopy(self._data)
