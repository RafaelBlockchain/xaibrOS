# xaibrOS/interface/abuse_protection.py

from __future__ import annotations

import time


class AbuseProtection:
    def __init__(self, max_requests: int = 60, window_seconds: int = 60) -> None:
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._requests: dict[str, list[float]] = {}

    def allow(self, key: str) -> bool:
        now = time.time()
        window_start = now - self.window_seconds
        history = [timestamp for timestamp in self._requests.get(key, []) if timestamp >= window_start]
        history.append(now)
        self._requests[key] = history
        return len(history) <= self.max_requests
