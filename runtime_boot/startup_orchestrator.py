# xaibrOS/runtime_boot/startup_orchestrator.py

from __future__ import annotations

from collections.abc import Awaitable, Callable

from xaibrOS.runtime_boot.boot_config import BootConfig

ModuleStarter = Callable[[], Awaitable[None]]


class StartupOrchestrator:
    def __init__(self, config: BootConfig) -> None:
        self.config = config
        self._starters: dict[str, ModuleStarter] = {}

    def register(self, module_name: str, starter: ModuleStarter) -> None:
        self._starters[module_name] = starter

    async def start_all(self) -> list[str]:
        started: list[str] = []

        ordered_modules = sorted(
            [module for module in self.config.modules if module.enabled],
            key=lambda item: item.order,
        )

        for module in ordered_modules:
            starter = self._starters.get(module.name)
            if starter is None:
                if module.required and self.config.fail_fast:
                    raise RuntimeError(f"Starter not registered for required module '{module.name}'.")
                continue

            await starter()
            started.append(module.name)

        return started
