from argon2 import PasswordHasher, Type
from argon2.exceptions import VerifyMismatchError

from accounting.database.users import UserRepository
from accounting.models.user import User


class AuthenticationService:
    """Register local accounts and manage one in-memory session."""

    def __init__(self, users: UserRepository) -> None:
        self._users = users
        self._hasher = PasswordHasher(type=Type.ID)
        self._current_user: User | None = None

    @property
    def current_user(self) -> User | None:
        return self._current_user

    def register(self, username: str, name: str, password: str) -> User:
        """Create an account without signing in."""
        username = username.strip()
        name = name.strip()
        if not username or not name or not password.strip():
            raise ValueError("Enter a name, username and password.")
        return self._users.create(username, name, self._hasher.hash(password))

    def login(self, username: str, password: str) -> User | None:
        """Start a new session or leave the session empty on failure."""
        self.logout()
        credentials = self._users.credentials(username.strip())
        if credentials is None:
            return None
        user, password_hash = credentials
        try:
            self._hasher.verify(password_hash, password)
        except VerifyMismatchError:
            return None
        self._current_user = user
        return user

    def logout(self) -> None:
        self._current_user = None

    def login_developer(self) -> User:
        username = "developer"
        password = "local-dev-password"

        if self._users.credentials(username) is None:
            self.register(username, "Developer", password)

        user = self.login(username, password)

        if user is None:
            raise RuntimeError("Developer login failed.")

        return user
