# xaibrOS/interface/streaming_manager.py

from __future__ import annotations

from typing import Any


class StreamingManager:
    def __init__(self) -> None:
        self._streams: dict[str, list[Any]] = {}

    def open_stream(self, stream_id: str) -> None:
        self._streams.setdefault(stream_id, [])

    def append(self, stream_id: str, chunk: Any) -> None:
        self._streams.setdefault(stream_id, []).append(chunk)

    def read(self, stream_id: str) -> list[Any]:
        return list(self._streams.get(stream_id, []))

    def close_stream(self, stream_id: str) -> list[Any]:
        return self._streams.pop(stream_id, [])
