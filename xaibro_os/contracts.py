# xaibrOS/xaibro_os/contracts.py

from __future__ import annotations

from enum import Enum


class ChannelType(str, Enum):
    VOICE = "voice"
    TEXT = "text"
    SYSTEM = "system"


class TurnState(str, Enum):
    OPEN = "open"
    PROCESSING = "processing"
    COMPLETED = "completed"
    INTERRUPTED = "interrupted"
    FAILED = "failed"


class IntentPriority(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"


class ExecutionStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    PARTIAL = "partial"
    FAILED = "failed"
    CANCELLED = "cancelled"


class OperatorKind(str, Enum):
    INTERNAL = "internal"
    EXTERNAL = "external"
    HYBRID = "hybrid"


class ResponseMode(str, Enum):
    STREAM = "stream"
    FINAL = "final"


class SafetyLevel(str, Enum):
    LOW = "low"
    GUARDED = "guarded"
    RESTRICTED = "restricted"
    BLOCKED = "blocked"


class ModuleState(str, Enum):
    REGISTERED = "registered"
    INITIALIZED = "initialized"
    STARTED = "started"
    STOPPED = "stopped"
    FAILED = "failed"
