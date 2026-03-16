# xaibrOS/conversation/long_context_manager.py

from __future__ import annotations

from typing import Any


class LongContextManager:
    def __init__(self, max_items: int = 100) -> None:
        self.max_items = max_items
        self._contexts: dict[str, list[Any]] = {}

    def append(self, session_id: str, item: Any) -> None:
        bucket = self._contexts.setdefault(session_id, [])
        bucket.append(item)
        if len(bucket) > self.max_items:
            del bucket[0 : len(bucket) - self.max_items]

    def get(self, session_id: str) -> list[Any]:
        return list(self._contexts.get(session_id, []))

    def clear(self, session_id: str) -> None:
        self._contexts.pop(session_id, None)
