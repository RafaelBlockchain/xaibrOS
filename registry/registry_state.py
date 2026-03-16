# xaibrOS/registry/registry_state.py

from __future__ import annotations

from enum import Enum


class RegistryState(str, Enum):
    READY = "ready"
    DEGRADED = "degraded"
    FAILED = "failed"
