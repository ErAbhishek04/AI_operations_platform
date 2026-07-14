from __future__ import annotations

import re
from typing import Any


class RetrievalAgent:
    """Retrieve evidence from a local, open-source-friendly knowledge base."""

    def __init__(self) -> None:
        self.knowledge_base: list[dict[str, Any]] = [
            {
                "title": "Pune complaint trend",
                "content": "Customer complaints in Pune increased during the last reporting window due to service disruptions and delayed follow-up.",
                "source": "local-knowledge-base",
                "keywords": ["pune", "complaint", "service", "follow-up"],
            },
            {
                "title": "Weekly sales record",
                "content": "Sales activity showed a steady increase in the last week with stronger conversion in urban regions.",
                "source": "local-knowledge-base",
                "keywords": ["sales", "report", "weekly", "conversion"],
            },
            {
                "title": "Berlin network outage",
                "content": "A network outage in Berlin was triggered by a routing failure during a planned maintenance window.",
                "source": "local-knowledge-base",
                "keywords": ["berlin", "network", "outage", "routing", "maintenance"],
            },
        ]

    def retrieve(self, goal: str) -> list[dict[str, str]]:
        normalized = re.sub(r"[^a-z0-9]+", " ", goal.lower()).strip()
        evidence: list[dict[str, str]] = []

        for item in self.knowledge_base:
            score = sum(1 for keyword in item["keywords"] if keyword in normalized)
            if score:
                evidence.append(
                    {
                        "title": item["title"],
                        "content": item["content"],
                        "source": item["source"],
                    }
                )

        if not evidence:
            evidence.append(
                {
                    "title": "General context",
                    "content": "No specific enterprise evidence was matched; the platform will request more context.",
                    "source": "fallback",
                }
            )

        return evidence
