# xaibrOS/memory_system/embedding_index.py

from __future__ import annotations

from typing import Any


class EmbeddingIndex:
    def __init__(self) -> None:
        self._vectors: dict[str, list[float]] = {}
        self._payloads: dict[str, dict[str, Any]] = {}

    def upsert(self, key: str, vector: list[float], payload: dict[str, Any] | None = None) -> None:
        self._vectors[key] = list(vector)
        self._payloads[key] = dict(payload or {})

    def get_vector(self, key: str) -> list[float] | None:
        vector = self._vectors.get(key)
        return list(vector) if vector is not None else None

    def get_payload(self, key: str) -> dict[str, Any] | None:
        payload = self._payloads.get(key)
        return dict(payload) if payload is not None else None
