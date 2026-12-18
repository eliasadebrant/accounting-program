from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True)
class HistoryEntry:
    """An action performed by a user, recorded with its date and time."""

    id: int
    user_id: int
    occurred_at: datetime
    action: str


@dataclass(frozen=True, slots=True)
class User:
    """Public identity of a registered user."""

    id: int
    username: str
    name: str
    history: tuple[HistoryEntry, ...] = ()


    