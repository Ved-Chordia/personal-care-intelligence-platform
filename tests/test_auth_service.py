
import pytest
from werkzeug.security import check_password_hash

from models.user import User
from services.auth_service import (
    AuthenticationError,
    authenticate_user,
    register_user,
)


def test_register_user_hashes_password(db_session):
    user = register_user(
        "Test User",
        "auth-hash-check-20261020@example.com",
        "StrongPass123!",
    )

    assert user.email == "auth-hash-check-20261020@example.com"    
    assert user.name == "Test User"
    assert user.password_hash != "StrongPass123!"
    assert check_password_hash(user.password_hash, "StrongPass123!")


def test_register_user_rejects_duplicate_email(db_session):
    register_user("First User", "same@example.com", "StrongPass123!")

    with pytest.raises(AuthenticationError):
        register_user("Second User", "SAME@example.com", "AnotherPass123!")


def test_register_user_rejects_short_password(db_session):
    with pytest.raises(ValueError):
        register_user("Test User", "short@example.com", "short")


def test_authenticate_user_with_valid_credentials(db_session):
    registered_user = register_user(
        "Test User",
        "login@example.com",
        "StrongPass123!",
    )

    authenticated_user = authenticate_user(
        " LOGIN@example.com ",
        "StrongPass123!",
    )

    assert authenticated_user.id == registered_user.id


def test_authenticate_user_rejects_wrong_password(db_session):
    register_user("Test User", "wrong@example.com", "StrongPass123!")

    with pytest.raises(AuthenticationError):
        authenticate_user("wrong@example.com", "WrongPassword123!")


def test_authenticate_user_rejects_inactive_user(db_session):
    user = register_user(
        "Test User",
        "inactive@example.com",
        "StrongPass123!",
    )

    user.is_active = False
    db_session.flush()

    with pytest.raises(AuthenticationError):
        authenticate_user("inactive@example.com", "StrongPass123!")
