# xaibrOS/world_awareness/cache_manager.py

from __future__ import annotations

import time
from typing import Any


class WorldCacheManager:
    def __init__(self, ttl_seconds: int = 300) -> None:
        self.ttl_seconds = ttl_seconds
        self._cache: dict[str, tuple[float, Any]] = {}

    def set(self, key: str, value: Any) -> None:
        self._cache[key] = (time.time(), value)

    def get(self, key: str) -> Any | None:
        item = self._cache.get(key)
        if item is None:
            return None
        created_at, value = item
        if (time.time() - created_at) > self.ttl_seconds:
            self._cache.pop(key, None)
            return None
        return value

    def clear(self) -> None:
        self._cache.clear()
