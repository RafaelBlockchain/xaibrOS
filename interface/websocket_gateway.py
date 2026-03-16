# xaibrOS/interface/websocket_gateway.py

from __future__ import annotations

from fastapi import WebSocket


class WebSocketGateway:
    async def accept(self, websocket: WebSocket) -> None:
        await websocket.accept()

    async def send_text(self, websocket: WebSocket, message: str) -> None:
        await websocket.send_text(message)

    async def close(self, websocket: WebSocket, code: int = 1000) -> None:
        await websocket.close(code=code)
