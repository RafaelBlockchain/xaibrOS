# xaibrOS/services/service_context.py

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class ServiceContext:
    name: str
    metadata: dict[str, Any] = field(default_factory=dict)
