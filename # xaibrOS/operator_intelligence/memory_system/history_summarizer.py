# xaibrOS/memory_system/history_summarizer.py

from __future__ import annotations

from typing import Any


class HistorySummarizer:
    def summarize(self, records: list[dict[str, Any]]) -> dict[str, Any]:
        return {
            "count": len(records),
            "items": list(records[-10:]),
        }
