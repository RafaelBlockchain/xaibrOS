# xaibrOS/memory_system/ttl_manager.py

from __future__ import annotations

import time
from typing import Any


class TTLManager:
    def __init__(self, ttl_seconds: int = 3600) -> None:
        self.ttl_seconds = ttl_seconds
        self._items: dict[str, tuple[float, Any]] = {}

    def set(self, key: str, value: Any) -> None:
        self._items[key] = (time.time(), value)

    def get(self, key: str) -> Any | None:
        item = self._items.get(key)
        if item is None:
            return None
        created_at, value = item
        if (time.time() - created_at) > self.ttl_seconds:
            self._items.pop(key, None)
            return None
        return value

    def delete(self, key: str) -> None:
        self._items.pop(key, None)
