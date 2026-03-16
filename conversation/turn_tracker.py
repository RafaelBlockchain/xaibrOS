# xaibrOS/conversation/turn_tracker.py

from __future__ import annotations

from typing import Any


class TurnTracker:
    def __init__(self) -> None:
        self._turns: dict[str, dict[str, Any]] = {}

    def open_turn(self, turn_id: str, payload: dict[str, Any]) -> None:
        self._turns[turn_id] = payload

    def get_turn(self, turn_id: str) -> dict[str, Any] | None:
        value = self._turns.get(turn_id)
        return dict(value) if value is not None else None

    def update_turn(self, turn_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        current = self._turns.get(turn_id, {})
        current.update(payload)
        self._turns[turn_id] = current
        return dict(current)

    def close_turn(self, turn_id: str) -> None:
        self._turns.pop(turn_id, None)
