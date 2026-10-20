
import re

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from werkzeug.security import check_password_hash, generate_password_hash

from extensions import db
from models.user import User


class AuthenticationError(Exception):
    """Raised when authentication or registration fails."""


def normalize_email(email: str) -> str:
    """Remove surrounding whitespace and normalize email casing."""
    if not isinstance(email, str):
        raise ValueError("A valid email address is required.")

    return email.strip().lower()


def register_user(name: str, email: str, password: str) -> User:
    """Validate input, securely hash the password, and create a user."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Name is required.")

    name = name.strip()

    if len(name) > 120:
        raise ValueError("Name must not exceed 120 characters.")

    email = normalize_email(email)

    if (
        len(email) > 254
        or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)
    ):
        raise ValueError("A valid email address is required.")

    if not isinstance(password, str) or len(password) < 8:
        raise ValueError("Password must contain at least 8 characters.")

    if len(password) > 1024:
        raise ValueError("Password is too long.")

    existing_user = db.session.scalar(
        select(User).where(User.email == email)
    )

    if existing_user is not None:
        raise AuthenticationError("An account with this email already exists.")

    user = User(
        name=name,
        email=email,
        password_hash=generate_password_hash(password),
    )

    try:
        db.session.add(user)
        db.session.flush()
        return user
    except IntegrityError:
        db.session.rollback()
        raise AuthenticationError(
            "An account with this email already exists."
        ) from None


def authenticate_user(email: str, password: str) -> User:
    """Verify credentials and reject inactive accounts."""
    email = normalize_email(email)

    if not isinstance(password, str) or not password:
        raise AuthenticationError("Invalid email or password.")

    user = db.session.scalar(
        select(User).where(User.email == email)
    )

    if (
        user is None
        or not check_password_hash(user.password_hash, password)
        or not user.is_active
    ):
        raise AuthenticationError("Invalid email or password.")

    return user
