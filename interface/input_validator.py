# xaibrOS/interface/input_validator.py

from __future__ import annotations

from xaibrOS.interface.request_models import UserRequest


class InputValidator:
    def validate(self, request: UserRequest) -> UserRequest:
        if not request.input_text and request.channel == "text":
            raise ValueError("input_text is required for text channel.")
        return request
