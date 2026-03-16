# xaibrOS/execution_runtime/resource_limiter.py

from __future__ import annotations


class ResourceLimiter:
    def __init__(self, max_memory_mb: int = 1024, max_cpu_percent: int = 80) -> None:
        self.max_memory_mb = max_memory_mb
        self.max_cpu_percent = max_cpu_percent

    def snapshot(self) -> dict[str, int]:
        return {
            "max_memory_mb": self.max_memory_mb,
            "max_cpu_percent": self.max_cpu_percent,
        }
