# xaibrOS/conversation/disambiguation.py

from __future__ import annotations


class Disambiguation:
    def is_ambiguous(self, text: str) -> bool:
        return len(text.strip().split()) <= 1

    def normalize(self, text: str) -> str:
        return " ".join(text.strip().split())
