from core.runtime.engine import RuntimeEngine

_engine = None

def bootstrap():
    global _engine
    _engine = RuntimeEngine()
    _engine.start()

def get_engine():
    return _engine
