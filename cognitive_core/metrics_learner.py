# xaibrOS/cognitive_core/metrics_learner.py

from __future__ import annotations

from typing import Any


class MetricsLearner:
    def __init__(self) -> None:
        self._metrics: list[dict[str, Any]] = []

    def record(self, metric: dict[str, Any]) -> None:
        self._metrics.append(metric)

    def all(self) -> list[dict[str, Any]]:
        return list(self._metrics)
