from sqlalchemy import select

from extensions import db
from models.user import User
from decimal import Decimal
from models.assessment import Assessment
from sqlalchemy.exc import IntegrityError

from models.user_profile import UserProfile

def test_user_can_be_saved_to_database(db_session):
    user = User(
        name="Test User",
        email="test.user@example.com",
        password_hash="test_hash_not_a_real_password",
    )

    db_session.add(user)
    db_session.flush()

    user_id = user.id

    assert user_id is not None

    saved_user = db_session.scalar(
        select(User).where(User.id == user_id)
    )

    assert saved_user is not None
    assert saved_user.name == "Test User"
    assert saved_user.email == "test.user@example.com"
    assert saved_user.is_active is True

def test_duplicate_email_is_rejected(db_session):
    from sqlalchemy.exc import IntegrityError

    first_user = User(
        name="First User",
        email="duplicate@example.com",
        password_hash="test_hash_1",
    )

    second_user = User(
        name="Second User",
        email="duplicate@example.com",
        password_hash="test_hash_2",
    )

    db_session.add(first_user)
    db_session.flush()

    db_session.add(second_user)

    try:
        db_session.flush()
        assert False, "Expected duplicate email to be rejected"
    except IntegrityError:
        db_session.rollback()

def test_user_profile_relationship_and_defaults(db_session):
    user = User(
        name="Profile Test User",
        email="profile.test@example.com",
        password_hash="test_hash_not_a_real_password",
    )

    profile = UserProfile(
        age=21,
        skin_type="oily",
        state_code="KA",
    )

    user.profile = profile
    db_session.add(user)
    db_session.flush()

    saved_user = db_session.get(User, user.id)

    assert saved_user is not None
    assert saved_user.profile is not None
    assert saved_user.profile.user_id == saved_user.id
    assert saved_user.profile.age == 21
    assert saved_user.profile.skin_type == "oily"
    assert saved_user.profile.state_code == "KA"
    assert saved_user.profile.budget_amount == Decimal("0.00")
    assert saved_user.profile.budget_currency == "INR"

def test_assessment_belongs_to_user(db_session):
    user = User(
        name="Assessment Test User",
        email="assessment.test@example.com",
        password_hash="test_hash_not_a_real_password",
    )

    assessment = Assessment(
        domain="skin",
        answers_json={
            "skin_type": "oily",
            "concerns": ["acne"],
        },
        summary="Test assessment summary",
    )

    user.assessments.append(assessment)
    db_session.add(user)
    db_session.flush()

    saved_assessment = db_session.get(Assessment, assessment.id)

    assert saved_assessment is not None
    assert saved_assessment.user_id == user.id
    assert saved_assessment.domain == "skin"
    assert saved_assessment.answers_json["skin_type"] == "oily"
    assert saved_assessment.summary == "Test assessment summary"

def test_assessment_rejects_invalid_domain(db_session):
    from sqlalchemy.exc import SQLAlchemyError

    user = User(
        name="Invalid Domain Test User",
        email="invalid.domain@example.com",
        password_hash="test_hash_not_a_real_password",
    )

    db_session.add(user)
    db_session.flush()

    assessment = Assessment(
        user_id=user.id,
        domain="teeth",
        answers_json={"concern": "test"},
    )

    db_session.add(assessment)

    try:
        db_session.flush()
        assert False, "Expected invalid assessment domain to be rejected"
    except SQLAlchemyError:
        db_session.rollback()