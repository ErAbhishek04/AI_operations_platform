from __future__ import annotations


class ReportAgent:
    """Generate a markdown report from the plan and evidence."""

    def generate_report(self, goal: str, plan: list[str], evidence: list[dict[str, str]], summary: str) -> str:
        lines = [f"# Report: {goal}", "", "## Summary", summary, "", "## Plan"]
        lines.extend(f"- {step}" for step in plan)
        lines.extend(["", "## Evidence"])
        for item in evidence:
            lines.append(f"- {item['title']}: {item['content']}")
        return "\n".join(lines)
