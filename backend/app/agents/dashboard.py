from __future__ import annotations


class DashboardAgent:
    """Create summary data for a dashboard view of recent operations."""

    def summarize(self, history: list[dict[str, object]]) -> dict[str, object]:
        return {
            "total_requests": len(history),
            "recent_topics": [entry.get("goal", "") for entry in history[-3:]],
            "status": "healthy",
        }
