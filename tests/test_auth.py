import pytest
from argon2 import PasswordHasher

from accounting.database.users import DuplicateUsernameError


def test_registration_hashes_and_salts_passwords(auth, users):
    user = auth.register(" asa ", " Åsa ", " shared ")
    assert (user.username, user.name) == ("asa", "Åsa")
    assert auth.current_user is None
    auth.register("lin", "Lin", " shared ")
    _, encoded = users.credentials("asa")
    assert encoded.startswith("$argon2id$")
    assert PasswordHasher().verify(encoded, " shared ")
    assert users.credentials("lin")[1] != encoded


def test_session(auth):
    user = auth.register("asa", "Åsa", "secret")
    assert auth.login(" asa ", "secret") == user
    assert auth.current_user == user
    auth.logout()
    assert auth.current_user is None


def test_login_failure_clears_session(auth):
    auth.register("pat", "Pat", "secret")
    assert auth.login("pat", "secret")
    assert auth.login("pat", "wrong") is None
    assert auth.current_user is None
    assert auth.login("missing", "secret") is None


def test_duplicate_username(auth):
    auth.register("pat", "Pat", "secret")
    with pytest.raises(DuplicateUsernameError):
        auth.register(" pat ", "Sam", "other")


@pytest.mark.parametrize("index", range(3))
def test_blank_fields_rejected(auth, index):
    fields = ["pat", "Pat", "secret"]
    fields[index] = "   "
    with pytest.raises(ValueError):
        auth.register(*fields)
