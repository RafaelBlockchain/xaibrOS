# xaibrOS/runtime_boot/hot_reload.py

from __future__ import annotations

from typing import Any


class HotReloadManager:
    def __init__(self) -> None:
        self._enabled = False
        self._tracked_modules: set[str] = set()

    def enable(self) -> None:
        self._enabled = True

    def disable(self) -> None:
        self._enabled = False

    def is_enabled(self) -> bool:
        return self._enabled

    def track(self, module_name: str) -> None:
        self._tracked_modules.add(module_name)

    def tracked_modules(self) -> list[str]:
        return sorted(self._tracked_modules)

    def reload(self) -> dict[str, Any]:
        return {
            "enabled": self._enabled,
            "reloaded_modules": self.tracked_modules() if self._enabled else [],
        }
