# xaibrOS/operator_intelligence/latency_cost_model.py

from __future__ import annotations


class LatencyCostModel:
    def score(self, latency_ms: float, cost_units: float) -> float:
        return float(latency_ms) + float(cost_units)
