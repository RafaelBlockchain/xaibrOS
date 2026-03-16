# xaibrOS/interface/attachment_handler.py

from __future__ import annotations

from pathlib import Path


class AttachmentHandler:
    def save(self, filename: str, content: bytes, directory: str | Path) -> Path:
        target_dir = Path(directory)
        target_dir.mkdir(parents=True, exist_ok=True)
        target_path = target_dir / filename
        target_path.write_bytes(content)
        return target_path
