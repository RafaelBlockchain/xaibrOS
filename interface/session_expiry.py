# xaibrOS/interface/session_expiry.py

from __future__ import annotations

import time


class SessionExpiry:
    def __init__(self, ttl_seconds: int = 3600) -> None:
        self.ttl_seconds = ttl_seconds
        self._sessions: dict[str, float] = {}

    def touch(self, session_id: str) -> None:
        self._sessions[session_id] = time.time()

    def is_expired(self, session_id: str) -> bool:
        last_seen = self._sessions.get(session_id)
        if last_seen is None:
            return True
        return (time.time() - last_seen) > self.ttl_seconds
