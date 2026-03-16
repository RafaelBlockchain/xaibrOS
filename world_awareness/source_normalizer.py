# xaibrOS/world_awareness/source_normalizer.py

from __future__ import annotations

from typing import Any


class SourceNormalizer:
    def normalize(self, source: dict[str, Any]) -> dict[str, Any]:
        return dict(source)
