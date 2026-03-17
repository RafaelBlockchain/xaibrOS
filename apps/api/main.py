from fastapi import FastAPI, WebSocket
import asyncio

from core.runtime.bootstrap import bootstrap, get_engine
from core.runtime.streaming_engine import StreamingSession

app = FastAPI()

@app.on_event("startup")
async def startup():
    bootstrap()

@app.websocket("/ws/stream")
async def stream(ws: WebSocket):
    await ws.accept()

    engine = get_engine()

    session = StreamingSession(
        engine.asr,
        engine.tts,
        engine.pipeline
    )

    async def receive_audio():
        while True:
            chunk = await ws.receive_bytes()
            await session.push_audio(chunk)

    async def send_audio():
        async for audio in session._tts_loop():
            await ws.send_bytes(audio)

    await asyncio.gather(
        receive_audio(),
        session.run(),
        send_audio()
    )
