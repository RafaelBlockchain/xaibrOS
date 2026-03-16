# xaibrOS/interface/response_models.py

from __future__ import annotations

from pydantic import BaseModel, Field


class UserResponse(BaseModel):
    session_id: str
    output_text: str
    status: str = "ok"
    metadata: dict[str, str] = Field(default_factory=dict)
