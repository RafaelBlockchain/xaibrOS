# xaibrOS/services/service_binding.py

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ServiceBinding:
    service_name: str
    implementation_name: str
