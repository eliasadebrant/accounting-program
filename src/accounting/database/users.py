import sqlite3

from accounting.models.user import User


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
