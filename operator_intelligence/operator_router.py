# xaibrOS/operator_intelligence/operator_router.py

from __future__ import annotations

from xaibrOS.xaibro_os.types import CognitiveIntent


class OperatorRouter:
    def route(self, intent: CognitiveIntent) -> str:
        if intent.intent_name == "urgent.assistance":
            return "priority_operator"
        return "default_operator"
