# xaibrOS/services/service_contract.py

from __future__ import annotations

from typing import Protocol


class ServiceContract(Protocol):
    name: str
