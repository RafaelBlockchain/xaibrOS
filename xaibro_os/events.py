# xaibrOS/xaibro_os/events.py

from __future__ import annotations

from typing import Final


class SystemTopics:
    SYSTEM_BOOTED: Final[str] = "system.booted"
    SYSTEM_SHUTDOWN: Final[str] = "system.shutdown"
    SYSTEM_HEALTH_CHANGED: Final[str] = "system.health.changed"

    AUDIO_FRAME_RECEIVED: Final[str] = "audio.frame.received"
    AUDIO_STREAM_STARTED: Final[str] = "audio.stream.started"
    AUDIO_STREAM_STOPPED: Final[str] = "audio.stream.stopped"

    TRANSCRIPT_PARTIAL: Final[str] = "transcript.partial"
    TRANSCRIPT_FINAL: Final[str] = "transcript.final"

    TURN_OPENED: Final[str] = "turn.opened"
    TURN_UPDATED: Final[str] = "turn.updated"
    TURN_COMPLETED: Final[str] = "turn.completed"
    TURN_INTERRUPTED: Final[str] = "turn.interrupted"

    INTENT_CLASSIFIED: Final[str] = "intent.classified"
    PLAN_CREATED: Final[str] = "plan.created"
    OPERATOR_SELECTED: Final[str] = "operator.selected"
    TASK_DISPATCHED: Final[str] = "task.dispatched"
    TASK_COMPLETED: Final[str] = "task.completed"
    TASK_FAILED: Final[str] = "task.failed"

    RESPONSE_DRAFTED: Final[str] = "response.drafted"
    TTS_STARTED: Final[str] = "tts.started"
    TTS_CHUNK_READY: Final[str] = "tts.chunk.ready"
    TTS_COMPLETED: Final[str] = "tts.completed"

    MEMORY_READ: Final[str] = "memory.read"
    MEMORY_WRITTEN: Final[str] = "memory.written"

    SECURITY_ALERT: Final[str] = "security.alert"
    SAFETY_BLOCKED: Final[str] = "safety.blocked"
