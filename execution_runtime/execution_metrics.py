# xaibrOS/execution_runtime/execution_metrics.py

from __future__ import annotations

from typing import Any


class ExecutionMetrics:
    def __init__(self) -> None:
        self._records: list[dict[str, Any]] = []

    def record(self, metric: dict[str, Any]) -> None:
        self._records.append(metric)

    def all(self) -> list[dict[str, Any]]:
        return list(self._records)
