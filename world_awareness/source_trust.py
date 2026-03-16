# xaibrOS/world_awareness/source_trust.py

from __future__ import annotations


class SourceTrust:
    def score(self, source_name: str) -> float:
        if not source_name.strip():
            return 0.0
        return 0.5
