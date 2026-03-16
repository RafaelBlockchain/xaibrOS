# xaibrOS/execution_runtime/circuit_breaker.py

from __future__ import annotations


class CircuitBreaker:
    def __init__(self, failure_threshold: int = 5) -> None:
        self.failure_threshold = failure_threshold
        self._failures = 0
        self._open = False

    def record_success(self) -> None:
        self._failures = 0
        self._open = False

    def record_failure(self) -> None:
        self._failures += 1
        if self._failures >= self.failure_threshold:
            self._open = True

    def is_open(self) -> bool:
        return self._open
