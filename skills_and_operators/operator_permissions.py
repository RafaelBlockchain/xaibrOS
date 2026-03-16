# xaibrOS/skills_and_operators/operator_permissions.py

from __future__ import annotations


class OperatorPermissions:
    def __init__(self) -> None:
        self._permissions: dict[str, set[str]] = {}

    def allow(self, operator_name: str, permission: str) -> None:
        self._permissions.setdefault(operator_name, set()).add(permission)

    def has_permission(self, operator_name: str, permission: str) -> bool:
        return permission in self._permissions.get(operator_name, set())
