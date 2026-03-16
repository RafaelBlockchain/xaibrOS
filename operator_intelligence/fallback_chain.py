# xaibrOS/operator_intelligence/fallback_chain.py

from __future__ import annotations


class FallbackChain:
    def __init__(self) -> None:
        self._chains: dict[str, list[str]] = {}

    def register(self, operator_name: str, fallbacks: list[str]) -> None:
        self._chains[operator_name] = list(fallbacks)

    def get(self, operator_name: str) -> list[str]:
        return list(self._chains.get(operator_name, []))
