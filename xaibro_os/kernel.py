# xaibrOS/xaibro_os/kernel.py

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from xaibrOS.xaibro_os.config import XAibrOSSettings, get_settings
from xaibrOS.xaibro_os.dependency_injection import ServiceContainer
from xaibrOS.xaibro_os.events import SystemTopics
from xaibrOS.xaibro_os.module_manager import ModuleManager
from xaibrOS.xaibro_os.state_store import StateStore
from xaibrOS.xaibro_os.system_bus import SystemBus


@dataclass(slots=True)
class KernelContext:
    settings: XAibrOSSettings
    container: ServiceContainer
    bus: SystemBus
    state: StateStore
    modules: ModuleManager
    metadata: dict[str, Any] = field(default_factory=dict)


class XAibrOSKernel:
    def __init__(self, settings: XAibrOSSettings | None = None) -> None:
        resolved_settings = settings or get_settings()
        self.context = KernelContext(
            settings=resolved_settings,
            container=ServiceContainer(),
            bus=SystemBus(buffer_size=resolved_settings.event_bus_buffer_size),
            state=StateStore(namespace=resolved_settings.state_store_namespace),
            modules=ModuleManager(),
        )
        self._booted = False

    def register_core_services(self) -> None:
        self.context.container.register_instance("settings", self.context.settings)
        self.context.container.register_instance("bus", self.context.bus)
        self.context.container.register_instance("state", self.context.state)
        self.context.container.register_instance("modules", self.context.modules)
        self.context.container.register_instance("kernel", self)

    async def boot(self) -> None:
        if self._booted:
            return

        self.register_core_services()
        await self.context.bus.start()

        await self.context.bus.publish(
            SystemTopics.SYSTEM_BOOTING,
            {
                "app_name": self.context.settings.app_name,
                "version": self.context.settings.version,
            },
        )

        await self.context.state.set(
            "kernel",
            {
                "app_name": self.context.settings.app_name,
                "version": self.context.settings.version,
                "environment": self.context.settings.environment,
                "booted": True,
            },
        )

        self._booted = True

        await self.context.bus.publish(
            SystemTopics.SYSTEM_BOOTED,
            {
                "app_name": self.context.settings.app_name,
                "version": self.context.settings.version,
            },
        )

    async def shutdown(self) -> None:
        if not self._booted:
            return

        for record in reversed(self.context.modules.all()):
            if record.state == "started":
                await self.context.modules.stop(record.name)

        await self.context.state.update("kernel", {"booted": False})

        await self.context.bus.publish(
            SystemTopics.SYSTEM_SHUTDOWN,
            {
                "app_name": self.context.settings.app_name,
                "version": self.context.settings.version,
            },
        )

        await self.context.bus.stop()
        self._booted = False

    @property
    def is_booted(self) -> bool:
        return self._booted
