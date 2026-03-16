# xaibrOS/execution_runtime/async_executor.py

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable
from typing import Any

AsyncCallable = Callable[..., Awaitable[Any]]


class AsyncExecutor:
    async def execute(self, func: AsyncCallable, *args: Any, **kwargs: Any) -> Any:
        return await func(*args, **kwargs)

    async def gather(self, tasks: list[Awaitable[Any]]) -> list[Any]:
        return await asyncio.gather(*tasks)
