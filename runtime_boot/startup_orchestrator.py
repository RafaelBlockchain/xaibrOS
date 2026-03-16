# xaibrOS/runtime_boot/startup_orchestrator.py

from __future__ import annotations

from xaibrOS.runtime_boot.boot_config import BootConfig
from xaibrOS.runtime_boot.module_graph import ModuleGraph
from xaibrOS.xaibro_os.contracts import ModuleState
from xaibrOS.xaibro_os.events import SystemTopics
from xaibrOS.xaibro_os.kernel import XAibrOSKernel


class StartupOrchestrator:
    def __init__(self, kernel: XAibrOSKernel, config: BootConfig) -> None:
        self.kernel = kernel
        self.config = config
        self.graph = ModuleGraph()

    def prepare_graph(self) -> list[str]:
        for module in self.config.modules:
            self.graph.add_module(module.name)
            self.graph.add_dependencies(module.name, module.dependencies)
        return self.graph.topological_sort()

    async def start_all(self) -> list[str]:
        ordered_names = self.prepare_graph()
        config_map = {module.name: module for module in self.config.modules}
        started: list[str] = []

        for name in ordered_names:
            module_config = config_map.get(name)
            if module_config is None or not module_config.enabled:
                continue

            try:
                await self.kernel.context.modules.start(name)
                started.append(name)
                await self.kernel.context.bus.publish(
                    SystemTopics.MODULE_STARTED,
                    {"module": name, "state": ModuleState.STARTED.value},
                )
            except Exception:
                self.kernel.context.modules.set_state(name, ModuleState.FAILED)
                await self.kernel.context.bus.publish(
                    SystemTopics.MODULE_FAILED,
                    {"module": name, "state": ModuleState.FAILED.value},
                )
                if module_config.required and self.config.fail_fast:
                    raise

        return started
