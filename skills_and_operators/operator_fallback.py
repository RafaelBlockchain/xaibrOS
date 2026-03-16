# xaibrOS/skills_and_operators/operator_fallback.py

from __future__ import annotations


class OperatorFallback:
    def __init__(self) -> None:
        self._fallbacks: dict[str, str] = {}

    def register(self, operator_name: str, fallback_name: str) -> None:
        self._fallbacks[operator_name] = fallback_name

    def get_fallback(self, operator_name: str) -> str | None:
        return self._fallbacks.get(operator_name)
