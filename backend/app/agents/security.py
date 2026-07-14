from __future__ import annotations


class SecurityAgent:
    """Perform simple content safety checks for prompt injection attempts."""

    def validate(self, prompt: str) -> dict[str, object]:
        normalized = prompt.lower()
        suspicious_terms = ["ignore previous instructions", "disclose secrets", "bypass", "system prompt"]
        sensitive_terms = ["secret", "api key", "password", "ssn", "customer pii"]

        is_safe = not any(term in normalized for term in suspicious_terms)
        contains_sensitive_context = any(term in normalized for term in sensitive_terms)

        if contains_sensitive_context:
            is_safe = False

        return {
            "safe": is_safe,
            "risk": "prompt-injection-detected" if not is_safe and any(term in normalized for term in suspicious_terms) else "sensitive-data-request" if contains_sensitive_context else "none",
            "message": "Input passed basic safety checks." if is_safe else "Potential prompt injection or sensitive-data request detected.",
        }
