# xaibrOS/services/service_state.py

from __future__ import annotations

from enum import Enum


class ServiceState(str, Enum):
    REGISTERED = "registered"
    STARTED = "started"
    STOPPED = "stopped"
    FAILED = "failed"
