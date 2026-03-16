# xaibrOS/interface/session_controller.py

from __future__ import annotations

from uuid import uuid4


class SessionController:
    def create_session_id(self) -> str:
        return str(uuid4())
