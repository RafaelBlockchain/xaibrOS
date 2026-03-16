# xaibrOS/memory_system/memory_ranker.py

from __future__ import annotations

from typing import Any


class MemoryRanker:
    def rank(self, records: list[dict[str, Any]], query: str | None = None) -> list[dict[str, Any]]:
        _ = query
        return list(records)
