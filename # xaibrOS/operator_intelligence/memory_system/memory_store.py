# xaibrOS/memory_system/memory_store.py

from __future__ import annotations

from typing import Any


class MemoryStore:
    def __init__(self) -> None:
        self._memory: dict[str, list[dict[str, Any]]] = {}

    def add(self, user_id: str, record: dict[str, Any]) -> None:
        self._memory.setdefault(user_id, []).append(record)

    def get(self, user_id: str) -> list[dict[str, Any]]:
        return list(self._memory.get(user_id, []))

    def clear(self, user_id: str) -> None:
        self._memory.pop(user_id, None)
