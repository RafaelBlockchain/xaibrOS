from action.operators.registry import register

def add(step):
    return step["a"] + step["b"]

register("math.add", add)
