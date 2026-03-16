# xaibrOS/cognitive_core/trust_risk_policy.py

from __future__ import annotations

from xaibrOS.xaibro_os.contracts import SafetyLevel
from xaibrOS.xaibro_os.types import CognitiveIntent


class TrustRiskPolicy:
    def evaluate(self, intent: CognitiveIntent) -> SafetyLevel:
        if intent.intent_name == "urgent.assistance":
            return SafetyLevel.GUARDED
        return SafetyLevel.LOW
