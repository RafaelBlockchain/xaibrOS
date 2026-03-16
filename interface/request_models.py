# xaibrOS/interface/request_models.py

from __future__ import annotations

from pydantic import BaseModel, Field


class UserRequest(BaseModel):
    session_id: str | None = None
    input_text: str | None = None
    channel: str = Field(default="text")
    metadata: dict[str, str] = Field(default_factory=dict)
