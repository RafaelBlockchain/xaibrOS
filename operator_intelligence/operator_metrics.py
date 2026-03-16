# xaibrOS/operator_intelligence/operator_metrics.py

from __future__ import annotations

from typing import Any


class OperatorMetrics:
    def __init__(self) -> None:
        self._metrics: dict[str, list[dict[str, Any]]] = {}

    def record(self, operator_name: str, metric: dict[str, Any]) -> None:
        self._metrics.setdefault(operator_name, []).append(metric)

    def get(self, operator_name: str) -> list[dict[str, Any]]:
        return list(self._metrics.get(operator_name, []))
