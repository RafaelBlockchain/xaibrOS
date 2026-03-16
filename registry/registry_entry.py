# xaibrOS/registry/registry_entry.py

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(slots=True)
class RegistryEntry:
    key: str
    value: Any
