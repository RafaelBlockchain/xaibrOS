# xaibrOS/skills_and_operators/tool_adapter.py

from __future__ import annotations

from typing import Any


class ToolAdapter:
    async def invoke(self, tool: Any, payload: dict[str, Any]) -> Any:
        if hasattr(tool, "execute"):
            return await tool.execute(payload)
        if callable(tool):
            return tool(payload)
        raise TypeError("Unsupported tool type.")
