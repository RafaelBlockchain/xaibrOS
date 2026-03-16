# xaibrOS/interface/sanitization.py

from __future__ import annotations


class Sanitizer:
    def clean_text(self, value: str) -> str:
        return " ".join(value.strip().split())
