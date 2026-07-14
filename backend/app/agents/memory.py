from __future__ import annotations

from datetime import datetime, timezone


class MemoryAgent:
    """Persist lightweight interaction history for the EAOP platform."""

    def __init__(self) -> None:
        self._history: list[dict[str, object]] = []

    def record(self, goal: str, summary: str, agents: list[str]) -> dict[str, object]:
        entry = {
            "goal": goal,
            "summary": summary,
            "agents": agents,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        self._history.append(entry)
        return entry

    def list(self, limit: int = 10) -> list[dict[str, object]]:
        return list(reversed(self._history[-limit:]))

    def clear(self) -> None:
        self._history.clear()
