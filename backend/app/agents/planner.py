from __future__ import annotations


class PlannerAgent:
    """Create a simple plan from a user request."""

    def create_plan(self, goal: str) -> list[str]:
        normalized_goal = goal.lower()

        if "report" in normalized_goal:
            return [
                "Query enterprise data sources for the requested time window",
                "Gather documentation and supporting files",
                "Summarize findings into a structured report",
                "Deliver the report with an executive summary",
            ]

        if "complaint" in normalized_goal or "customer" in normalized_goal:
            return [
                "Inspect complaint and support data",
                "Cross-reference customer context from PDFs or knowledge bases",
                "Identify likely drivers and regional patterns",
                "Prepare a concise incident summary with follow-up actions",
            ]

        return [
            "Understand the user intent and relevant context",
            "Collect evidence from the best data source",
            "Generate an answer or action plan",
            "Present a concise summary for the user",
        ]
