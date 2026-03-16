# xaibrOS/conversation/tone_controller.py

from __future__ import annotations


class ToneController:
    def select_tone(self, session_mode: str | None = None) -> str:
        if session_mode == "voice":
            return "natural"
        if session_mode == "system":
            return "precise"
        return "balanced"
