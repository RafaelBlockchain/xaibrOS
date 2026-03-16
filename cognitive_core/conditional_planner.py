# xaibrOS/cognitive_core/conditional_planner.py

from __future__ import annotations

from xaibrOS.xaibro_os.types import CognitiveIntent, ExecutionPlan


class ConditionalPlanner:
    def build_plan(self, intent: CognitiveIntent) -> ExecutionPlan:
        steps = [{"name": "classify"}]

        if intent.intent_name == "urgent.assistance":
            steps.append({"name": "priority_route"})
        else:
            steps.append({"name": "standard_route"})

        return ExecutionPlan(
            session_id=intent.session_id,
            turn_id=intent.turn_id,
            intent_name=intent.intent_name,
            steps=steps,
            selected_operator="default_operator",
            timeout_seconds=30.0,
            requires_confirmation=False,
        )
