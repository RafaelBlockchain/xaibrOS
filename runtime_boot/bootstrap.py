# xaibrOS/runtime_boot/bootstrap.py

from __future__ import annotations

from xaibrOS.runtime_boot.boot_config import BootConfig, BootModuleConfig
from xaibrOS.runtime_boot.startup_orchestrator import StartupOrchestrator
from xaibrOS.xaibro_os.events import SystemTopics
from xaibrOS.xaibro_os.kernel import XAibrOSKernel


async def bootstrap_kernel(kernel: XAibrOSKernel) -> XAibrOSKernel:
    await kernel.boot()

    boot_config = BootConfig(
        modules=[
            BootModuleConfig(name="core.kernel", order=1),
            BootModuleConfig(name="core.state", order=2),
            BootModuleConfig(name="core.bus", order=3),
        ]
    )

    orchestrator = StartupOrchestrator(config=boot_config)

    async def start_kernel_module() -> None:
        await kernel.context.state.update("bootstrap", {"kernel": "ready"})

    async def start_state_module() -> None:
        await kernel.context.state.update("bootstrap", {"state": "ready"})

    async def start_bus_module() -> None:
        await kernel.context.state.update("bootstrap", {"bus": "ready"})

    orchestrator.register("core.kernel", start_kernel_module)
    orchestrator.register("core.state", start_state_module)
    orchestrator.register("core.bus", start_bus_module)

    started_modules = await orchestrator.start_all()

    await kernel.context.state.update(
        "bootstrap",
        {
            "completed": True,
            "started_modules": started_modules,
        },
    )

    await kernel.context.bus.publish(
        SystemTopics.SYSTEM_BOOTED,
        {
            "app_name": kernel.context.settings.app_name,
            "version": kernel.context.settings.version,
            "started_modules": started_modules,
        },
    )

    return kernel
