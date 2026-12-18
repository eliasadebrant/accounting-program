from dataclasses import FrozenInstanceError, asdict

import pytest

from accounting.models.user import User


def test_user_only_contains_immutable_identity():
    user = User(1, "asa", "Åsa")
    assert asdict(user) == {"id": 1, "username": "asa", "name": "Åsa"}
    with pytest.raises(FrozenInstanceError):
        user.name = "Other"
