# xaibrOS/conversation/policy_engine.py

from __future__ import annotations

from typing import Any


class ConversationPolicyEngine:
    def __init__(self) -> None:
        self._policies: dict[str, Any] = {}

    def register(self, name: str, policy: Any) -> None:
        self._policies[name] = policy

    def get(self, name: str) -> Any:
        return self._policies.get(name)
