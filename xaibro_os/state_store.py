# xaibrOS/xaibro_os/state_store.py

from __future__ import annotations

import asyncio
from copy import deepcopy
from typing import Any


class StateStore:
    def __init__(self, namespace: str = "xaibros") -> None:
        self._namespace = namespace
        self._state: dict[str, Any] = {}
        self._lock = asyncio.Lock()

    @property
    def namespace(self) -> str:
        return self._namespace

    async def get(self, key: str, default: Any = None) -> Any:
        async with self._lock:
            return deepcopy(self._state.get(key, default))

    async def set(self, key: str, value: Any) -> None:
        async with self._lock:
            self._state[key] = deepcopy(value)

    async def update(self, key: str, value: dict[str, Any]) -> dict[str, Any]:
        async with self._lock:
            current = self._state.get(key, {})
            if not isinstance(current, dict):
                current = {}
            current.update(deepcopy(value))
            self._state[key] = current
            return deepcopy(current)

    async def delete(self, key: str) -> None:
        async with self._lock:
            self._state.pop(key, None)

    async def has(self, key: str) -> bool:
        async with self._lock:
            return key in self._state

    async def keys(self) -> list[str]:
        async with self._lock:
            return list(self._state.keys())

    async def snapshot(self) -> dict[str, Any]:
        async with self._lock:
            return deepcopy(self._state)

    async def clear(self) -> None:
        async with self._lock:
            self._state.clear()
