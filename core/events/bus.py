class EventBus:
    def __init__(self):
        self.subs = {}

    def emit(self, e, d):
        for fn in self.subs.get(e, []):
            fn(d)

    def on(self, e, fn):
        self.subs.setdefault(e, []).append(fn)
