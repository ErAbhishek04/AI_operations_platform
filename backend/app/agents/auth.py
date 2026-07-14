from __future__ import annotations


class AuthAgent:
    """Provide a simple authentication stub for demo users."""

    def __init__(self) -> None:
        self._users = {
            "admin": "admin123",
            "analyst": "analyst123",
        }

    def authenticate(self, username: str, password: str) -> bool:
        return self._users.get(username) == password
