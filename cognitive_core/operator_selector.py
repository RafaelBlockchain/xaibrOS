# xaibrOS/cognitive_core/operator_selector.py

from __future__ import annotations

from xaibrOS.xaibro_os.types import CognitiveIntent, ExecutionPlan


class OperatorSelector:
    def select(self, intent: CognitiveIntent) -> ExecutionPlan:
        operator_name = "default_operator"

        if intent.intent_name == "urgent.assistance":
            operator_name = "priority_operator"

        return ExecutionPlan(
            session_id=intent.session_id,
            turn_id=intent.turn_id,
            intent_name=intent.intent_name,
            steps=[{"name": "execute_operator", "operator": operator_name}],
            selected_operator=operator_name,
            timeout_seconds=30.0,
            requires_confirmation=False,
        )
