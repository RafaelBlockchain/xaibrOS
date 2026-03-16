# xaibrOS/world_awareness/device_adapter.py

from __future__ import annotations

from typing import Any


class DeviceAdapter:
    def snapshot(self) -> dict[str, Any]:
        return {
            "device": "unknown",
            "capabilities": [],
        }
