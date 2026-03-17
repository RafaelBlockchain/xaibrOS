# xaibros/apps/api/main.py
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from core.runtime.bootstrap import bootstrap, get_engine
from speech.asr.service import ASRService
from speech.tts.service import TTSService

app = FastAPI()

asr = ASRService()
tts = TTSService()

@app.on_event("startup")
async def startup():
    bootstrap()

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.websocket("/ws/voice")
async def voice_ws(ws: WebSocket):
    await ws.accept()
    engine = get_engine()
    try:
        while True:
            data = await ws.receive_bytes()
            text = asr.transcribe(data)
            result = await engine.pipeline.run({"text": text})
            response_text = str(result)
            audio = tts.synthesize(response_text)
            await ws.send_json({"transcript": text, "result": result})
            await ws.send_bytes(audio)
    except WebSocketDisconnect:
        pass

# xaibros/speech/asr/service.py
import tempfile
import subprocess

class ASRService:
    def transcribe(self, audio_bytes):
        with tempfile.NamedTemporaryFile(suffix=".wav") as f:
            f.write(audio_bytes)
            f.flush()
            try:
                result = subprocess.check_output(["whisper", f.name, "--model", "base", "--language", "en"])
                return result.decode()
            except Exception:
                return ""

# xaibros/speech/tts/service.py
import subprocess
import tempfile

class TTSService:
    def synthesize(self, text):
        with tempfile.NamedTemporaryFile(suffix=".wav") as f:
            try:
                subprocess.run(["espeak", text, "-w", f.name])
                return f.read()
            except Exception:
                return b""

# xaibros/core/orchestration/pipeline.py
from cognition.intent_engine.detector import detect_intent
from action.planner.planner import create_plan
from action.execution.executor import execute_plan
from cognition.memory.short_term import ShortTermMemory

memory = ShortTermMemory()

class Pipeline:
    async def run(self, input_data):
        memory.set("last_input", input_data)
        intent = detect_intent(input_data)
        plan = create_plan(intent)
        result = execute_plan(plan)
        memory.set("last_result", result)
        return result

# xaibros/cognition/intent_engine/detector.py

def detect_intent(input_data):
    text = input_data.get("text", "").lower()
    if "sum" in text or "+" in text:
        return {"intent": "math.add", "a": 1, "b": 2}
    if "hello" in text:
        return {"intent": "greet"}
    return {"intent": "unknown"}

# xaibros/action/planner/planner.py

def create_plan(intent):
    if intent.get("intent") == "math.add":
        return {"steps": [{"op": "math.add", "a": intent.get("a"), "b": intent.get("b")}]} 
    if intent.get("intent") == "greet":
        return {"steps": [{"op": "system.echo", "text": "hola"}]} 
    return {"steps": []}

# xaibros/action/execution/executor.py
from action.operators.registry import get

def execute_plan(plan):
    results = []
    for step in plan.get("steps", []):
        op = get(step.get("op"))
        if op:
            results.append(op(step))
    return {"results": results}

# xaibros/action/operators/registry.py
OPERATORS = {}

def register(name, fn):
    OPERATORS[name] = fn

def get(name):
    return OPERATORS.get(name)

# xaibros/action/operators/math.py
from action.operators.registry import register

def add_op(step):
    return step.get("a", 0) + step.get("b", 0)

register("math.add", add_op)

# xaibros/action/operators/system.py
from action.operators.registry import register

def echo(step):
    return step.get("text", "")

register("system.echo", echo)

# xaibros/cognition/memory/short_term.py
class ShortTermMemory:
    def __init__(self):
        self.data = {}

    def set(self, key, value):
        self.data[key] = value

    def get(self, key):
        return self.data.get(key)

# xaibros/core/runtime/bootstrap.py
from core.runtime.engine import RuntimeEngine

_engine = None

def bootstrap():
    global _engine
    _engine = RuntimeEngine()
    _engine.start()

def get_engine():
    return _engine

# xaibros/core/runtime/engine.py
from core.orchestration.pipeline import Pipeline

class RuntimeEngine:
    def __init__(self):
        self.pipeline = Pipeline()

    def start(self):
        pass

# xaibros/security/policies/engine.py
class PolicyEngine:
    def validate(self, action):
        return True

# xaibros/infrastructure/observability/logging.py
import logging

logger = logging.getLogger("xaibros")

# xaibros/core/events/bus.py
class EventBus:
    def __init__(self):
        self.subscribers = {}

    def emit(self, event, data):
        for fn in self.subscribers.get(event, []):
            fn(data)

    def subscribe(self, event, fn):
        self.subscribers.setdefault(event, []).append(fn)

# xaibros/shared/utils/time.py
import datetime

def now():
    return datetime.datetime.utcnow()
