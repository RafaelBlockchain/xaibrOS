# xaibrOS/runtime_boot/restart_policy.py

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class RestartPolicy:
    max_retries: int = 3
    backoff_seconds: float = 1.0
    exponential_backoff: bool = True

    def next_delay(self, attempt: int) -> float:
        if attempt <= 1:
            return self.backoff_seconds
        if self.exponential_backoff:
            return self.backoff_seconds * (2 ** (attempt - 1))
        return self.backoff_seconds
