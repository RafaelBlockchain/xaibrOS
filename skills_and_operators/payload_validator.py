# xaibrOS/skills_and_operators/payload_validator.py

from __future__ import annotations

from typing import Any


class PayloadValidator:
    def validate(self, payload: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(payload, dict):
            raise TypeError("Payload must be a dictionary.")
        return payload
