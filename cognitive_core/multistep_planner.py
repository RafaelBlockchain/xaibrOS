# xaibrOS/cognitive_core/multistep_planner.py

from __future__ import annotations

from xaibrOS.xaibro_os.types import CognitiveIntent, ExecutionPlan


class MultistepPlanner:
    def build_plan(self, intent: CognitiveIntent) -> ExecutionPlan:
        return ExecutionPlan(
            session_id=intent.session_id,
            turn_id=intent.turn_id,
            intent_name=intent.intent_name,
            steps=[
                {"name": "analyze_intent"},
                {"name": "select_operator"},
                {"name": "execute"},
                {"name": "prepare_response"},
            ],
            selected_operator="default_operator",
            timeout_seconds=45.0,
            requires_confirmation=False,
        )
