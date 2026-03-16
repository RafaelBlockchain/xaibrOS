# xaibrOS/world_awareness/snapshot_store.py

from __future__ import annotations

from typing import Any


class SnapshotStore:
    def __init__(self) -> None:
        self._snapshots: dict[str, dict[str, Any]] = {}

    def set(self, key: str, snapshot: dict[str, Any]) -> None:
        self._snapshots[key] = dict(snapshot)

    def get(self, key: str) -> dict[str, Any] | None:
        snapshot = self._snapshots.get(key)
        return dict(snapshot) if snapshot is not None else None

    def delete(self, key: str) -> None:
        self._snapshots.pop(key, None)
