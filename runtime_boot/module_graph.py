# xaibrOS/runtime_boot/module_graph.py

from __future__ import annotations

from collections import defaultdict, deque


class ModuleGraph:
    def __init__(self) -> None:
        self._graph: dict[str, set[str]] = defaultdict(set)

    def add_module(self, module_name: str) -> None:
        self._graph.setdefault(module_name, set())

    def add_dependency(self, module_name: str, dependency_name: str) -> None:
        self._graph[module_name].add(dependency_name)
        self._graph.setdefault(dependency_name, set())

    def add_dependencies(self, module_name: str, dependencies: list[str]) -> None:
        for dependency in dependencies:
            self.add_dependency(module_name, dependency)

    def dependencies_of(self, module_name: str) -> set[str]:
        return set(self._graph.get(module_name, set()))

    def topological_sort(self) -> list[str]:
        indegree: dict[str, int] = {node: 0 for node in self._graph}
        reverse_edges: dict[str, set[str]] = defaultdict(set)

        for node, deps in self._graph.items():
            for dep in deps:
                indegree[node] += 1
                reverse_edges[dep].add(node)

        queue = deque(sorted(node for node, degree in indegree.items() if degree == 0))
        ordered: list[str] = []

        while queue:
            current = queue.popleft()
            ordered.append(current)

            for dependent in sorted(reverse_edges.get(current, set())):
                indegree[dependent] -= 1
                if indegree[dependent] == 0:
                    queue.append(dependent)

        if len(ordered) != len(self._graph):
            raise RuntimeError("Cyclic dependency detected in module graph.")

        return ordered

    def snapshot(self) -> dict[str, list[str]]:
        return {module: sorted(deps) for module, deps in self._graph.items()}
