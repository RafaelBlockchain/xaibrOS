# xaibrOS/conversation/conversation_manager.py

from __future__ import annotations

from typing import Any


class ConversationManager:
    def __init__(self) -> None:
        self._sessions: dict[str, list[dict[str, Any]]] = {}

    def append_turn(self, session_id: str, turn: dict[str, Any]) -> None:
        self._sessions.setdefault(session_id, []).append(turn)

    def get_turns(self, session_id: str) -> list[dict[str, Any]]:
        return list(self._sessions.get(session_id, []))

    def last_turn(self, session_id: str) -> dict[str, Any] | None:
        turns = self._sessions.get(session_id, [])
        return turns[-1] if turns else None

    def clear(self, session_id: str) -> None:
        self._sessions.pop(session_id, None)
