# xaibrOS/interface/api_server.py

from __future__ import annotations

from fastapi import FastAPI


def create_api_server() -> FastAPI:
    app = FastAPI(title="xaibrOS Interface API")
    return app
