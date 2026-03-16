# xaibrOS/conversation/grounding.py

from __future__ import annotations

from typing import Any


class Grounding:
    def __init__(self) -> None:
        self._facts: dict[str, dict[str, Any]] = {}

    def set_fact(self, session_id: str, key: str, value: Any) -> None:
        self._facts.setdefault(session_id, {})[key] = value

    def get_fact(self, session_id: str, key: str, default: Any = None) -> Any:
        return self._facts.get(session_id, {}).get(key, default)

    def snapshot(self, session_id: str) -> dict[str, Any]:
        return dict(self._facts.get(session_id, {}))
