# xaibrOS/memory_system/deduplicator.py

from __future__ import annotations

from typing import Any


class Deduplicator:
    def deduplicate(self, records: list[dict[str, Any]]) -> list[dict[str, Any]]:
        seen: set[str] = set()
        result: list[dict[str, Any]] = []

        for record in records:
            marker = str(sorted(record.items()))
            if marker in seen:
                continue
            seen.add(marker)
            result.append(record)

        return result
