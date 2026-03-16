# xaibrOS/execution_runtime/error_isolation.py

from __future__ import annotations

from collections.abc import Callable
from typing import Any


class ErrorIsolation:
    def protect(self, func: Callable[..., Any], *args: Any, **kwargs: Any) -> tuple[bool, Any]:
        try:
            return True, func(*args, **kwargs)
        except Exception as exc:
            return False, exc
