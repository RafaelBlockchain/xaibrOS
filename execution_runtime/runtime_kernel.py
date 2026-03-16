# xaibrOS/execution_runtime/runtime_kernel.py

from __future__ import annotations

from typing import Any


class RuntimeKernel:
    def __init__(self) -> None:
        self._running = False
        self._metadata: dict[str, Any] = {}

    def start(self) -> None:
        self._running = True

    def stop(self) -> None:
        self._running = False

    def is_running(self) -> bool:
        return self._running

    def set_metadata(self, key: str, value: Any) -> None:
        self._metadata[key] = value

    def get_metadata(self, key: str, default: Any = None) -> Any:
        return self._metadata.get(key, default)
