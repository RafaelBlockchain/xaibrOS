# xaibrOS/skills_and_operators/operator_versioning.py

from __future__ import annotations


class OperatorVersioning:
    def __init__(self) -> None:
        self._versions: dict[str, str] = {}

    def set_version(self, operator_name: str, version: str) -> None:
        self._versions[operator_name] = version

    def get_version(self, operator_name: str) -> str | None:
        return self._versions.get(operator_name)
