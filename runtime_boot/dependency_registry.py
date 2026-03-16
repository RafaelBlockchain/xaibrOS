# xaibrOS/runtime_boot/dependency_registry.py

from __future__ import annotations

from collections import defaultdict


class DependencyRegistry:
    def __init__(self) -> None:
        self._dependencies: dict[str, set[str]] = defaultdict(set)

    def register(self, module_name: str, depends_on: list[str] | set[str] | tuple[str, ...]) -> None:
        self._dependencies[module_name].update(depends_on)

    def get_dependencies(self, module_name: str) -> set[str]:
        return set(self._dependencies.get(module_name, set()))

    def modules(self) -> list[str]:
        return sorted(self._dependencies.keys())

    def snapshot(self) -> dict[str, list[str]]:
        return {module: sorted(deps) for module, deps in self._dependencies.items()}
