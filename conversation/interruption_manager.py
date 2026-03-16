# xaibrOS/conversation/interruption_manager.py

from __future__ import annotations


class InterruptionManager:
    def __init__(self) -> None:
        self._interrupted_turns: set[str] = set()

    def mark_interrupted(self, turn_id: str) -> None:
        self._interrupted_turns.add(turn_id)

    def is_interrupted(self, turn_id: str) -> bool:
        return turn_id in self._interrupted_turns

    def clear(self, turn_id: str) -> None:
        self._interrupted_turns.discard(turn_id)
