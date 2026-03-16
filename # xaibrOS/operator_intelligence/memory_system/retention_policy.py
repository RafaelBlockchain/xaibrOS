# xaibrOS/memory_system/retention_policy.py

from __future__ import annotations


class RetentionPolicy:
    def __init__(self, max_records_per_user: int = 1000) -> None:
        self.max_records_per_user = max_records_per_user

    def apply(self, records: list[dict[str, object]]) -> list[dict[str, object]]:
        if len(records) <= self.max_records_per_user:
            return list(records)
        return list(records[-self.max_records_per_user :])
