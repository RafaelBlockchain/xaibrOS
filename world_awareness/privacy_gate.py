# xaibrOS/world_awareness/privacy_gate.py

from __future__ import annotations


class PrivacyGate:
    def allow(self, scope: str) -> bool:
        return bool(scope.strip())
