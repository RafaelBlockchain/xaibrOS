# xaibrOS/cognitive_core/budget_manager.py

from __future__ import annotations


class BudgetManager:
    def __init__(self, token_budget: int = 10000, time_budget_seconds: float = 30.0) -> None:
        self.token_budget = token_budget
        self.time_budget_seconds = time_budget_seconds

    def snapshot(self) -> dict[str, float | int]:
        return {
            "token_budget": self.token_budget,
            "time_budget_seconds": self.time_budget_seconds,
        }
