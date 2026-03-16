# xaibrOS/cognitive_core/ab_router.py

from __future__ import annotations

from hashlib import sha256


class ABRouter:
    def route(self, key: str) -> str:
        digest = sha256(key.encode("utf-8")).hexdigest()
        return "A" if int(digest, 16) % 2 == 0 else "B"
