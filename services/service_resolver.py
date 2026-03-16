# xaibrOS/services/service_resolver.py

from __future__ import annotations

from typing import Any

from xaibrOS.services.service_registry import ServiceRegistry
from xaibrOS.xaibro_os.dependency_injection import ServiceContainer


class ServiceResolver:
    def __init__(self, registry: ServiceRegistry, container: ServiceContainer) -> None:
        self.registry = registry
        self.container = container

    def resolve(self, service_name: str) -> Any:
        implementation = self.registry.resolve(service_name)
        if implementation is None:
            raise KeyError(f"Service '{service_name}' is not registered.")
        return self.container.resolve(implementation)
