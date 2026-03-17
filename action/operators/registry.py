OPS = {}

def register(name, fn):
    OPS[name] = fn

def get(name):
    return OPS.get(name)
