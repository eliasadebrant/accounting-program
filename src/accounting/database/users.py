import sqlite3
from datetime import datetime, timezone

from accounting.models.user import HistoryEntry, User


class DuplicateUsernameError(ValueError):
    """The requested username is already registered."""


class UserRepository:
    """Store users and retrieve credentials for authentication."""

    def __init__(self, connection: sqlite3.Connection) -> None:
        self.connection = connection

    def create(self, username: str, name: str, password_hash: str) -> User:
        """Let the unique constraint arbitrate concurrent registrations."""
        with self.connection:
            cursor = self.connection.execute(
                """
                INSERT INTO users (username, name, password_hash)
                VALUES (?, ?, ?) ON CONFLICT(username) DO NOTHING
                """,
                (username, name, password_hash),
            )
            if cursor.rowcount == 0:
                raise DuplicateUsernameError("Username already taken.")
            return User(cursor.lastrowid, username, name)

    def credentials(self, username: str) -> tuple[User, str] | None:
        row = self.connection.execute(
            "SELECT id, username, name, password_hash "
            "FROM users WHERE username = ?",
            (username,),
        ).fetchone()
        if row is None:
            return None
        return User(*row[:3]), row[3]

    def history(self, user_id: int) -> tuple[HistoryEntry, ...]:
        rows = self.connection.execute(
            "SELECT id, user_id, occurred_at, action FROM user_history "
            "WHERE user_id = ? ORDER BY occurred_at DESC, id DESC", (user_id,),
        ).fetchall()
        return tuple(HistoryEntry(row[0], row[1], datetime.fromisoformat(row[2]), row[3]) for row in rows)

    def add_history(self, user_id: int, action: str, occurred_at: datetime | None = None) -> HistoryEntry:
        stamp = occurred_at or datetime.now(timezone.utc)
        with self.connection:
            cursor = self.connection.execute(
                "INSERT INTO user_history (user_id, occurred_at, action) VALUES (?, ?, ?)",
                (user_id, stamp.isoformat(), action),
            )
        return HistoryEntry(cursor.lastrowid, user_id, stamp, action)
    
