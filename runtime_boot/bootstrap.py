# xaibrOS/runtime_boot/bootstrap.py

from __future__ import annotations

from xaibrOS.runtime_boot.boot_config import BootConfig, BootModuleConfig
from xaibrOS.runtime_boot.startup_orchestrator import StartupOrchestrator
from xaibrOS.xaibro_os.contracts import ModuleState
from xaibrOS.xaibro_os.events import SystemTopics
from xaibrOS.xaibro_os.kernel import XAibrOSKernel


async def bootstrap_kernel(kernel: XAibrOSKernel) -> XAibrOSKernel:
    await kernel.boot()

    modules = [
        BootModuleConfig(name="conversation", order=10, dependencies=[]),
        BootModuleConfig(name="memory_system", order=20, dependencies=[]),
        BootModuleConfig(name="cognitive_core", order=30, dependencies=["conversation", "memory_system"]),
        BootModuleConfig(name="operator_intelligence", order=40, dependencies=["cognitive_core"]),
        BootModuleConfig(name="skills_and_operators", order=50, dependencies=["operator_intelligence"]),
        BootModuleConfig(name="execution_runtime", order=60, dependencies=["skills_and_operators"]),
        BootModuleConfig(name="text_to_speech", order=70, dependencies=["execution_runtime"]),
    ]

    for module in modules:
        kernel.context.modules.register(
            module.name,
            dependencies=module.dependencies,
            starter=_build_module_starter(kernel, module.name),
            stopper=_build_module_stopper(kernel, module.name),
            metadata={"boot_order": str(module.order)},
        )
        await kernel.context.bus.publish(
            SystemTopics.MODULE_REGISTERED,
            {"module": module.name, "dependencies": module.dependencies},
        )

    orchestrator = StartupOrchestrator(kernel=kernel, config=BootConfig(modules=modules))
    started_modules = await orchestrator.start_all()

    await kernel.context.state.set(
        "bootstrap",
        {
            "completed": True,
            "started_modules": started_modules,
        },
    )

    return kernel


def _build_module_starter(kernel: XAibrOSKernel, module_name: str):
    async def _starter() -> None:
        kernel.context.modules.set_state(module_name, ModuleState.INITIALIZED)
        await kernel.context.bus.publish(
            SystemTopics.MODULE_INITIALIZED,
            {"module": module_name, "state": ModuleState.INITIALIZED.value},
        )

    return _starter


def _build_module_stopper(kernel: XAibrOSKernel, module_name: str):
    async def _stopper() -> None:
        await kernel.context.bus.publish(
            SystemTopics.MODULE_STOPPED,
            {"module": module_name, "state": ModuleState.STOPPED.value},
        )

    return _stopper
