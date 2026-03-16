# xaibrOS/operator_intelligence/execution_planner.py

from __future__ import annotations

from xaibrOS.xaibro_os.types import CognitiveIntent, ExecutionPlan


class ExecutionPlanner:
    def plan(self, intent: CognitiveIntent, operator_name: str) -> ExecutionPlan:
        return ExecutionPlan(
            session_id=intent.session_id,
            turn_id=intent.turn_id,
            intent_name=intent.intent_name,
            steps=[
                {"name": "route_operator", "operator": operator_name},
                {"name": "execute_operator", "operator": operator_name},
            ],
            selected_operator=operator_name,
            timeout_seconds=30.0,
            requires_confirmation=False,
        )
