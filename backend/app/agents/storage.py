from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class FileStorage:
    """Persist execution history to a local JSON file for simple durability."""

    def __init__(self, path: str | None = None) -> None:
        self.path = Path(path or "storage/history.json")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self.path.write_text("[]", encoding="utf-8")

    def load(self) -> list[dict[str, Any]]:
        return json.loads(self.path.read_text(encoding="utf-8"))

    def save(self, entries: list[dict[str, Any]]) -> None:
        self.path.write_text(json.dumps(entries, indent=2), encoding="utf-8")
