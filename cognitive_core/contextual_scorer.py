# xaibrOS/cognitive_core/contextual_scorer.py

from __future__ import annotations

from typing import Any


class ContextualScorer:
    def score(self, query: str, context: list[Any]) -> float:
        if not query.strip():
            return 0.0
        if not context:
            return 0.5
        return min(1.0, 0.5 + (len(context) * 0.01))
