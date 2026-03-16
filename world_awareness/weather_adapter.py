# xaibrOS/world_awareness/weather_adapter.py

from __future__ import annotations

from typing import Any


class WeatherAdapter:
    async def fetch(self, location: str) -> dict[str, Any]:
        return {
            "location": location,
            "status": "unavailable",
            "forecast": [],
        }
