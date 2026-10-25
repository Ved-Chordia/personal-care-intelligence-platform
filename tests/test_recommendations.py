import uuid
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch

from services.recommendation_service import (
    AssessmentNotFoundError,
    get_recommendations,
)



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

    affordable = SimpleNamespace(
        name="Affordable Cleanser",
        is_active=True,
        availability_status="available",
        price_amount=Decimal("350.00"),
        price_currency="INR",
    )
    expensive = SimpleNamespace(
        name="Expensive Cleanser",
        is_active=True,
        availability_status="available",
        price_amount=Decimal("650.00"),
        price_currency="INR",
    )
    unknown_price = SimpleNamespace(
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
            return_value=[affordable, expensive, unknown_price],
        ),
    ):
        result = get_recommendations(user_id=1, domain="skin")

    assert result == [affordable]


def test_get_recommendations_rejects_inactive_user():
    user = SimpleNamespace(id=1, is_active=False, profile=None)

    with patch(
        "services.recommendation_service.db.session.get",
        return_value=user,
    ):
        try:
            get_recommendations(user_id=1, domain="skin")
            assert False, "Expected inactive user to be rejected"
        except ValueError as exc:
            assert str(exc) == "An active user is required."



def test_get_recommendations_rejects_user_without_profile():
    user = SimpleNamespace(id=1, is_active=True, profile=None)
    assessment = SimpleNamespace(id=1, domain="skin")

    with (
        patch(
            "services.recommendation_service.db.session.get",
            return_value=user,
        ),
        patch(
            "services.recommendation_service.get_latest_assessment",
            return_value=assessment,
        ),
    ):
        try:
            get_recommendations(user_id=1, domain="skin")
            assert False, "Expected missing profile to be rejected"
        except ValueError as exc:
            assert str(exc) == "User profile is required for recommendations."



def test_get_recommendations_rejects_missing_assessment():
    user = SimpleNamespace(
        id=1,
        is_active=True,
        profile=SimpleNamespace(
            budget_amount=Decimal("500.00"),
            budget_currency="INR",
        ),
    )

    with (
        patch(
            "services.recommendation_service.db.session.get",
            return_value=user,
        ),
        patch(
            "services.recommendation_service.get_latest_assessment",
            side_effect=AssessmentNotFoundError(
                "No skin assessment was found for this user."
            ),
        ),
    ):
        try:
            get_recommendations(user_id=1, domain="skin")
            assert False, "Expected missing assessment to be rejected"
        except AssessmentNotFoundError:
            pass


def test_get_recommendations_successfully(client):
    email = f"recommendations-{uuid.uuid4().hex}@example.com"
    password = "SecureTestPass123!"

    register_response = client.post(
        "/api/auth/register",
        json={
            "name": "Recommendation Test User",
            "email": email,
            "password": password,
        },
    )
    assert register_response.status_code == 201

    login_response = client.post(
        "/api/auth/login",
        json={"email": email, "password": password},
    )
    assert login_response.status_code == 200

    product = SimpleNamespace(
        id=101,
        name="Affordable Cleanser",
        brand="Test Brand",
        category="cleanser",
        description="A test cleanser for oily skin.",
        price_amount=Decimal("350.00"),
        price_currency="INR",
        product_url="https://example.com/cleanser",
        marketplace="Test Store",
        availability_status="available",
        last_verified_at=None,
    )

    with patch(
        "routes.assessment_routes.get_recommendations",
        return_value=[product],
    ):
        response = client.get("/api/recommendations/skin")

    assert response.status_code == 200

    data = response.get_json()
    assert data["domain"] == "skin"
    assert data["count"] == 1
    assert len(data["recommendations"]) == 1

    recommendation = data["recommendations"][0]
    assert recommendation["id"] == 101
    assert recommendation["name"] == "Affordable Cleanser"
    assert recommendation["price_amount"] == "350.00"
    assert recommendation["price_currency"] == "INR"
    assert recommendation["last_verified_at"] is None
