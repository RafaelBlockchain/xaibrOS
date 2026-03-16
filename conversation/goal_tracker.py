# xaibrOS/conversation/goal_tracker.py

from __future__ import annotations


class GoalTracker:
    def __init__(self) -> None:
        self._goals: dict[str, str] = {}

    def set_goal(self, session_id: str, goal: str) -> None:
        self._goals[session_id] = goal

    def get_goal(self, session_id: str) -> str | None:
        return self._goals.get(session_id)

    def clear_goal(self, session_id: str) -> None:
        self._goals.pop(session_id, None)
