# xaibrOS/interface/reconnection_manager.py

from __future__ import annotations


class ReconnectionManager:
    def __init__(self) -> None:
        self._attempts: dict[str, int] = {}

    def record_attempt(self, session_id: str) -> int:
        self._attempts[session_id] = self._attempts.get(session_id, 0) + 1
        return self._attempts[session_id]

    def reset(self, session_id: str) -> None:
        self._attempts.pop(session_id, None)
