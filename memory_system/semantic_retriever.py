# xaibrOS/memory_system/semantic_retriever.py

from __future__ import annotations

from typing import Any


class SemanticRetriever:
    def __init__(self, memory_store: Any | None = None) -> None:
        self.memory_store = memory_store

    def retrieve(self, user_id: str, query: str) -> list[dict[str, Any]]:
        if self.memory_store is None or not query.strip():
            return []
        return self.memory_store.get(user_id)
