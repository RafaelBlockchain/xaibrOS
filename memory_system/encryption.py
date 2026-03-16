# xaibrOS/memory_system/encryption.py

from __future__ import annotations

import base64


class MemoryEncryption:
    def encode(self, value: str) -> str:
        return base64.b64encode(value.encode("utf-8")).decode("utf-8")

    def decode(self, value: str) -> str:
        return base64.b64decode(value.encode("utf-8")).decode("utf-8")
