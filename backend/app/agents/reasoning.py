from __future__ import annotations


class ReasoningAgent:
    """Turn a plan into a high-level explanation and summary."""

    def synthesize(self, goal: str, plan: list[str]) -> str:
        return (
            f"The platform will coordinate retrieval and execution for '{goal}'. "
            f"The plan includes {len(plan)} steps that span document understanding, "
            "data access, and report generation."
        )
