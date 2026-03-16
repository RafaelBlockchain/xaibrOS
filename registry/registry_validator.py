# xaibrOS/registry/registry_validator.py

from __future__ import annotations


class RegistryValidator:
    def validate_key(self, key: str) -> str:
        normalized = key.strip()
        if not normalized:
            raise ValueError("Registry key cannot be empty.")
        return normalized
