# xaibrOS/xaibro_os/types.py

from __future__ import annotations

import time
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field

from xaibrOS.xaibro_os.contracts import (
    ChannelType,
    ExecutionStatus,
    IntentPriority,
    ModuleState,
    OperatorKind,
    ResponseMode,
    SafetyLevel,
    TurnState,
)


class BaseEnvelope(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    correlation_id: str | None = None
    causation_id: str | None = None
    created_at: float = Field(default_factory=time.time)
    metadata: dict[str, Any] = Field(default_factory=dict)


class AudioFrame(BaseEnvelope):
    session_id: str
    stream_id: str
    sample_rate: int
    channels: int = 1
    chunk_index: int = 0
    is_final: bool = False
    audio_bytes: bytes


class TranscriptChunk(BaseEnvelope):
    session_id: str
    turn_id: str
    text: str
    language: str | None = None
    confidence: float | None = None
    is_partial: bool = True
    is_final: bool = False


class UserTurn(BaseEnvelope):
    session_id: str
    turn_id: str
    channel: ChannelType = ChannelType.VOICE
    text: str
    state: TurnState = TurnState.OPEN
    language: str | None = None
    references: list[str] = Field(default_factory=list)


class CognitiveIntent(BaseEnvelope):
    session_id: str
    turn_id: str
    intent_name: str
    priority: IntentPriority = IntentPriority.NORMAL
    confidence: float = 0.0
    entities: dict[str, Any] = Field(default_factory=dict)
    constraints: dict[str, Any] = Field(default_factory=dict)
    safety_level: SafetyLevel = SafetyLevel.GUARDED


class ExecutionPlan(BaseEnvelope):
    session_id: str
    turn_id: str
    intent_name: str
    steps: list[dict[str, Any]] = Field(default_factory=list)
    selected_operator: str | None = None
    timeout_seconds: float | None = None
    requires_confirmation: bool = False


class OperatorTask(BaseEnvelope):
    session_id: str
    turn_id: str
    operator_name: str
    operator_kind: OperatorKind = OperatorKind.INTERNAL
    payload: dict[str, Any] = Field(default_factory=dict)
    timeout_seconds: float | None = None


class ExecutionResult(BaseEnvelope):
    session_id: str
    turn_id: str
    status: ExecutionStatus = ExecutionStatus.PENDING
    operator_name: str | None = None
    output: dict[str, Any] = Field(default_factory=dict)
    errors: list[str] = Field(default_factory=list)


class ResponseDraft(BaseEnvelope):
    session_id: str
    turn_id: str
    text: str
    mode: ResponseMode = ResponseMode.FINAL
    should_speak: bool = True
    voice_profile: str | None = None


class SynthesizedVoice(BaseEnvelope):
    session_id: str
    turn_id: str
    text: str
    audio_bytes: bytes
    sample_rate: int
    format: str = "wav"


class ModuleRecord(BaseModel):
    name: str
    state: ModuleState = ModuleState.REGISTERED
    dependencies: list[str] = Field(default_factory=list)
    metadata: dict[str, Any] = Field(default_factory=dict)
