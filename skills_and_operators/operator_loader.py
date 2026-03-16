# xaibrOS/skills_and_operators/operator_loader.py

from __future__ import annotations

from typing import Any


class OperatorLoader:
    def __init__(self) -> None:
        self._loaded: dict[str, Any] = {}

    def load(self, name: str, operator: Any) -> None:
        self._loaded[name] = operator

    def get(self, name: str) -> Any:
        if name not in self._loaded:
            raise KeyError(f"Operator '{name}' is not loaded.")
        return self._loaded[name]
