# xaibrOS/execution_runtime/task_scheduler.py

from __future__ import annotations

from collections import deque
from typing import Any


class TaskScheduler:
    def __init__(self) -> None:
        self._queue: deque[dict[str, Any]] = deque()

    def schedule(self, task: dict[str, Any]) -> None:
        self._queue.append(task)

    def next_task(self) -> dict[str, Any] | None:
        if not self._queue:
            return None
        return self._queue.popleft()

    def size(self) -> int:
        return len(self._queue)
