# xaibrOS/cognitive_core/capability_guard.py

from __future__ import annotations


class CapabilityGuard:
    def __init__(self) -> None:
        self._blocked_capabilities: set[str] = set()

    def block(self, capability: str) -> None:
        self._blocked_capabilities.add(capability)

    def allow(self, capability: str) -> bool:
        return capability not in self._blocked_capabilities
