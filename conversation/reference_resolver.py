# xaibrOS/conversation/reference_resolver.py

from __future__ import annotations

import re


class ReferenceResolver:
    _pronouns = {"eso", "esa", "ese", "esto", "aquello", "él", "ella", "ellos", "ellas"}

    def extract_references(self, text: str) -> list[str]:
        tokens = re.findall(r"\w+", text.lower())
        return [token for token in tokens if token in self._pronouns]
