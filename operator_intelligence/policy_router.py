# xaibrOS/operator_intelligence/policy_router.py

from __future__ import annotations

from xaibrOS.xaibro_os.contracts import SafetyLevel
from xaibrOS.xaibro_os.types import CognitiveIntent


class PolicyRouter:
    def route(self, intent: CognitiveIntent) -> str:
        if intent.safety_level in {SafetyLevel.RESTRICTED, SafetyLevel.BLOCKED}:
            return "guarded_operator"
        return "default_operator"
