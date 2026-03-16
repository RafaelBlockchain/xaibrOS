# xaibrOS/services/service_locator.py

from __future__ import annotations

from typing import Any

from xaibrOS.xaibro_os.dependency_injection import ServiceContainer


class ServiceLocator:
    def __init__(self, container: ServiceContainer) -> None:
        self.container = container

    def get(self, name: str) -> Any:
        return self.container.resolve(name)
