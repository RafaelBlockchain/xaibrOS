# xaibrOS/world_awareness/context_adapter.py

from __future__ import annotations

from typing import Any


class ContextAdapter:
    def adapt(self, context: dict[str, Any]) -> dict[str, Any]:
        return dict(context)
