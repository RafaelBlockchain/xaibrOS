# xaibrOS/memory_system/user_partitioning.py

from __future__ import annotations


class UserPartitioning:
    def partition_key(self, user_id: str, namespace: str = "default") -> str:
        return f"{namespace}:{user_id}"
