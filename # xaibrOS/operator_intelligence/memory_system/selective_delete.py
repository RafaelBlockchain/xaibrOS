# xaibrOS/memory_system/selective_delete.py

from __future__ import annotations

from typing import Any


class SelectiveDelete:
    def delete_by_key(self, records: list[dict[str, Any]], key: str, value: Any) -> list[dict[str, Any]]:
        return [record for record in records if record.get(key) != value]
