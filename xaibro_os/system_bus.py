# xaibrOS/xaibro_os/system_bus.py

from __future__ import annotations

import asyncio
from collections import defaultdict
from collections.abc import Awaitable, Callable
from typing import Any

EventHandler = Callable[[Any], Awaitable[None]]


class SystemBus:
    def __init__(self, buffer_size: int = 10000) -> None:
        self._buffer_size = buffer_size
        self._channels: dict[str, list[EventHandler]] = defaultdict(list)
        self._queue: asyncio.Queue[tuple[str, Any]] = asyncio.Queue(maxsize=buffer_size)
        self._running = False
        self._worker_task: asyncio.Task[None] | None = None

    def subscribe(self, topic: str, handler: EventHandler) -> None:
        if handler not in self._channels[topic]:
            self._channels[topic].append(handler)

    def unsubscribe(self, topic: str, handler: EventHandler) -> None:
        if topic in self._channels and handler in self._channels[topic]:
            self._channels[topic].remove(handler)
            if not self._channels[topic]:
                del self._channels[topic]

    async def publish(self, topic: str, payload: Any) -> None:
        await self._queue.put((topic, payload))

    async def start(self) -> None:
        if self._running:
            return
        self._running = True
        self._worker_task = asyncio.create_task(self._dispatch_loop())

    async def stop(self) -> None:
        self._running = False
        if self._worker_task is not None:
            self._worker_task.cancel()
            try:
                await self._worker_task
            except asyncio.CancelledError:
                pass
            self._worker_task = None

    async def _dispatch_loop(self) -> None:
        while self._running:
            topic, payload = await self._queue.get()
            handlers = list(self._channels.get(topic, []))
            if handlers:
                await asyncio.gather(*(handler(payload) for handler in handlers), return_exceptions=True)
            self._queue.task_done()
