# xaibrOS/skills_and_operators/operator_contracts.py

from __future__ import annotations

from typing import Any, Protocol


class OperatorProtocol(Protocol):
    name: str

    async def execute(self, payload: dict[str, Any]) -> dict[str, Any]:
        ...
