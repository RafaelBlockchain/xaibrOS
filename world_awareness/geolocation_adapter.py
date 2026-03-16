# xaibrOS/world_awareness/geolocation_adapter.py

from __future__ import annotations

from typing import Any


class GeolocationAdapter:
    async def resolve(self, ip_address: str) -> dict[str, Any]:
        return {
            "ip_address": ip_address,
            "location": None,
        }
