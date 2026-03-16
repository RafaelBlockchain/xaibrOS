# xaibrOS/operator_intelligence/operator_ranker.py

from __future__ import annotations

from typing import Any


class OperatorRanker:
    def rank(self, operators: list[str], signals: dict[str, Any] | None = None) -> list[str]:
        _ = signals or {}
        return sorted(operators)
