# xaibrOS/world_awareness/telemetry.py

from __future__ import annotations

from typing import Any


class WorldAwarenessTelemetry:
    def __init__(self) -> None:
        self._events: list[dict[str, Any]] = []

    def record(self, event: dict[str, Any]) -> None:
        self._events.append(event)

    def all(self) -> list[dict[str, Any]]:
        return list(self._events)
