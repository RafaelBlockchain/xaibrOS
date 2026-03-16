# xaibrOS/xaibro_os/module_manager.py

from __future__ import annotations

from collections.abc import Awaitable, Callable
from typing import Any

from xaibrOS.xaibro_os.contracts import ModuleState
from xaibrOS.xaibro_os.types import ModuleRecord

ModuleHook = Callable[[], Awaitable[None]]


class ModuleManager:
    def __init__(self) -> None:
        self._records: dict[str, ModuleRecord] = {}
        self._starters: dict[str, ModuleHook] = {}
        self._stoppers: dict[str, ModuleHook] = {}

    def register(
        self,
        name: str,
        *,
        dependencies: list[str] | None = None,
        starter: ModuleHook | None = None,
        stopper: ModuleHook | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        self._records[name] = ModuleRecord(
            name=name,
            state=ModuleState.REGISTERED,
            dependencies=dependencies or [],
            metadata=metadata or {},
        )
        if starter is not None:
            self._starters[name] = starter
        if stopper is not None:
            self._stoppers[name] = stopper

    def get(self, name: str) -> ModuleRecord:
        if name not in self._records:
            raise KeyError(f"Module '{name}' is not registered.")
        return self._records[name]

    def all(self) -> list[ModuleRecord]:
        return list(self._records.values())

    def set_state(self, name: str, state: ModuleState) -> None:
        record = self.get(name)
        self._records[name] = record.model_copy(update={"state": state})

    async def start(self, name: str) -> None:
        starter = self._starters.get(name)
        if starter is not None:
            await starter()
        self.set_state(name, ModuleState.STARTED)

    async def stop(self, name: str) -> None:
        stopper = self._stoppers.get(name)
        if stopper is not None:
            await stopper()
        self.set_state(name, ModuleState.STOPPED)
