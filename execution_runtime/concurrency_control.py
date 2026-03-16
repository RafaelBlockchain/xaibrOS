# xaibrOS/execution_runtime/concurrency_control.py

from __future__ import annotations

import asyncio


class ConcurrencyControl:
    def __init__(self, limit: int = 10) -> None:
        self._semaphore = asyncio.Semaphore(limit)

    async def __aenter__(self) -> "ConcurrencyControl":
        await self._semaphore.acquire()
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        self._semaphore.release()
