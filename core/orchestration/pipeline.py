from cognition.intent_engine.detector import detect_intent
from action.planner.planner import create_plan
from action.execution.executor import execute_plan
from cognition.memory.memory import Memory

memory = Memory()

class Pipeline:
    async def run(self, input_data):
        memory.set("last_input", input_data)

        intent = detect_intent(input_data)
        plan = create_plan(intent)
        result = execute_plan(plan)

        memory.set("last_result", result)
        return result
