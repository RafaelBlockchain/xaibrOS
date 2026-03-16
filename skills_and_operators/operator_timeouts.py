# xaibrOS/skills_and_operators/operator_timeouts.py

from __future__ import annotations


class OperatorTimeouts:
    def __init__(self, default_timeout_seconds: float = 30.0) -> None:
        self.default_timeout_seconds = default_timeout_seconds
        self._timeouts: dict[str, float] = {}

    def set_timeout(self, operator_name: str, timeout_seconds: float) -> None:
        self._timeouts[operator_name] = timeout_seconds

    def get_timeout(self, operator_name: str) -> float:
        return self._timeouts.get(operator_name, self.default_timeout_seconds)
