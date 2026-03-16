# xaibrOS/world_awareness/calendar_adapter.py

from __future__ import annotations

from typing import Any


class CalendarAdapter:
    async def events_for(self, user_id: str) -> list[dict[str, Any]]:
        _ = user_id
        return []
