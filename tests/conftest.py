from contextlib import closing

import pytest

from accounting.database.connection import connect, initialize
from accounting.database.users import UserRepository
from accounting.services.auth import AuthenticationService


@pytest.fixture
def db(tmp_path):
    with closing(connect(tmp_path / "test.sqlite3")) as connection:
        initialize(connection)
        yield connection


@pytest.fixture
def users(db):
    return UserRepository(db)


@pytest.fixture
def auth(users):
    return AuthenticationService(users)
