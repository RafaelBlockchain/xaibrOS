from action.operators.registry import get

def execute_plan(plan):
    results = []

    for step in plan["steps"]:
        fn = get(step["op"])
        if fn:
            results.append(fn(step))

    return {"results": results}
