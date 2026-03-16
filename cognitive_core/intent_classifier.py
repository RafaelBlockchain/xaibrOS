# xaibrOS/cognitive_core/intent_classifier.py

from __future__ import annotations

from xaibrOS.xaibro_os.contracts import IntentPriority, SafetyLevel
from xaibrOS.xaibro_os.types import CognitiveIntent, UserTurn


class IntentClassifier:
    def classify(self, turn: UserTurn) -> CognitiveIntent:
        text = turn.text.strip().lower()

        intent_name = "general.query"
        priority = IntentPriority.NORMAL
        safety_level = SafetyLevel.GUARDED

        if any(word in text for word in ("ayuda", "emergencia", "urgente")):
            intent_name = "urgent.assistance"
            priority = IntentPriority.HIGH

        return CognitiveIntent(
            session_id=turn.session_id,
            turn_id=turn.turn_id,
            intent_name=intent_name,
            priority=priority,
            confidence=0.75,
            entities={},
            constraints={},
            safety_level=safety_level,
        )
