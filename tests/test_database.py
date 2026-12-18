from contextlib import closing

import pytest

from accounting.database.connection import connect, initialize
from accounting.database.users import DuplicateUsernameError, UserRepository
from accounting.models.user import User


def test_initialization_and_persistence(tmp_path):
    path = tmp_path / "data" / "test.db"
    with closing(connect(path)) as db:
        initialize(db)
        user = UserRepository(db).create("o'neil", "Pat", "hash")
    with closing(connect(path)) as db:
        initialize(db)
        assert db.execute("PRAGMA foreign_keys").fetchone() == (1,)
        users = UserRepository(db)
        assert users.credentials("o'neil") == (user, "hash")
        assert users.credentials("' OR 1=1 --") is None


def test_duplicate_preserves_original_and_allows_next_insert(users):
    first = users.create("pat", "Pat", "first")
    assert first == User(1, "pat", "Pat")
    with pytest.raises(DuplicateUsernameError):
        users.create("pat", "Other", "second")
    assert users.credentials("pat") == (first, "first")
    assert users.create("sam", "Sam", "third").id != first.id
