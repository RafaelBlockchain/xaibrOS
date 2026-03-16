# xaibrOS/execution_runtime/retry_policy.py

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from typing import Any


class RetryPolicy:
    def __init__(self, retries: int = 3, delay_seconds: float = 0.5) -> None:
        self.retries = retries
        self.delay_seconds = delay_seconds

    async def run(self, operation: Callable[[], Awaitable[Any]]) -> Any:
        last_error: Exception | None = None

        for attempt in range(1, self.retries + 1):
            try:
                return await operation()
            except Exception as exc:
                last_error = exc
                if attempt < self.retries:
                    await asyncio.sleep(self.delay_seconds)

        if last_error is not None:
            raise last_error
