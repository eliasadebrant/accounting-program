from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class User:
    """Public identity of a registered user."""

    id: int
    username: str
    name: str
