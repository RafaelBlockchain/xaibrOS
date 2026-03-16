# xaibrOS/world_awareness/web_adapter.py

from __future__ import annotations

from typing import Any


class WebAdapter:
    async def search(self, query: str) -> list[dict[str, Any]]:
        return [{"query": query, "results": []}]
