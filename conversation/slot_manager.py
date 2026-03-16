# xaibrOS/conversation/slot_manager.py

from __future__ import annotations

from typing import Any


class SlotManager:
    def __init__(self) -> None:
        self._slots: dict[str, dict[str, Any]] = {}

    def set_slot(self, session_id: str, key: str, value: Any) -> None:
        self._slots.setdefault(session_id, {})[key] = value

    def get_slot(self, session_id: str, key: str, default: Any = None) -> Any:
        return self._slots.get(session_id, {}).get(key, default)

    def get_all(self, session_id: str) -> dict[str, Any]:
        return dict(self._slots.get(session_id, {}))

    def clear(self, session_id: str) -> None:
        self._slots.pop(session_id, None)
