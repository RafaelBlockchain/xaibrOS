# xaibrOS/conversation/dialogue_repair.py

from __future__ import annotations


class DialogueRepair:
    def needs_repair(self, text: str) -> bool:
        return not bool(text and text.strip())

    def repair(self, text: str) -> str:
        return text.strip() if text else ""
