# xaibrOS/execution_runtime/timeout_manager.py

from __future__ import annotations

import asyncio
from typing import Any, Awaitable


class TimeoutManager:
    async def run(self, awaitable: Awaitable[Any], timeout_seconds: float) -> Any:
        return await asyncio.wait_for(awaitable, timeout=timeout_seconds)
