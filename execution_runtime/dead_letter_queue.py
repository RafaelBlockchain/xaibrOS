# xaibrOS/execution_runtime/dead_letter_queue.py

from __future__ import annotations

from typing import Any


class DeadLetterQueue:
    def __init__(self) -> None:
        self._items: list[dict[str, Any]] = []

    def push(self, item: dict[str, Any]) -> None:
        self._items.append(item)

    def all(self) -> list[dict[str, Any]]:
        return list(self._items)

    def clear(self) -> None:
        self._items.clear()
