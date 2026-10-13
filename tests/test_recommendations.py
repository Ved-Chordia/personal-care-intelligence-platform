from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch
from services.recommendation_service import AssessmentNotFoundError
from services.recommendation_service import get_recommendations


def test_get_recommendations_returns_affordable_matching_products():
    user = SimpleNamespace(
        id=1,
        is_active=True,
        profile=SimpleNamespace(
            budget_amount=Decimal("500.00"),
            budget_currency="INR",
        ),
    )

    assessment = SimpleNamespace(id=10, domain="skin")

    affordable_product = SimpleNamespace(
        name="Affordable Cleanser",
        is_active=True,
        availability_status="available",
        price_amount=Decimal("350.00"),
        price_currency="INR",
    )

    expensive_product = SimpleNamespace(
        name="Expensive Cleanser",
        is_active=True,
        availability_status="available",
        price_amount=Decimal("650.00"),
        price_currency="INR",
    )

    unknown_price_product = SimpleNamespace(
        name="Unknown Price Cleanser",
        is_active=True,
        availability_status="available",
        price_amount=None,
        price_currency=None,
    )

    with (
        patch(
            "services.recommendation_service.get_latest_assessment",
            return_value=assessment,
        ),
        patch(
            "services.recommendation_service.db.session.get",
            return_value=user,
        ),
        patch(
            "services.recommendation_service.find_matching_products",
            return_value=[
                affordable_product,
                expensive_product,
                unknown_price_product,
            ],
        ),
    ):
        result = get_recommendations(user_id=1, domain="skin")

    assert result == [affordable_product]

def test_get_recommendations_rejects_inactive_user():
    user = SimpleNamespace(
        id=1,
        is_active=False,
        profile=SimpleNamespace(
            budget_amount=Decimal("500.00"),
            budget_currency="INR",
        ),
    )

    assessment = SimpleNamespace(id=10, domain="skin")

    with (
        patch(
            "services.recommendation_service.get_latest_assessment",
            return_value=assessment,
        ),
        patch(
            "services.recommendation_service.db.session.get",
            return_value=user,
        ),
    ):
        try:
            get_recommendations(user_id=1, domain="skin")
            assert False, "Expected inactive user to be rejected"
        except ValueError as exc:
            assert str(exc) == "An active user is required."


def test_get_recommendations_rejects_user_without_profile():
    user = SimpleNamespace(
        id=1,
        is_active=True,
        profile=None,
    )

    assessment = SimpleNamespace(id=10, domain="skin")

    with (
        patch(
            "services.recommendation_service.get_latest_assessment",
            return_value=assessment,
        ),
        patch(
            "services.recommendation_service.db.session.get",
            return_value=user,
        ),
    ):
        try:
            get_recommendations(user_id=1, domain="skin")
            assert False, "Expected missing profile to be rejected"
        except ValueError as exc:
            assert str(exc) == "User profile is required for recommendations."

def test_get_recommendations_rejects_missing_assessment():
    with patch(
        "services.recommendation_service.get_latest_assessment",
        side_effect=AssessmentNotFoundError(
            "No skin assessment was found for this user."
        ),
    ):
        try:
            get_recommendations(user_id=1, domain="skin")
            assert False, "Expected missing assessment to be rejected"
        except AssessmentNotFoundError:
            pass
