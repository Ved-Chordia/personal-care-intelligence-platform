from sqlalchemy import select
from models.user import User
from extensions import db
from models.assessment import Assessment
from models.product import Product
from decimal import Decimal
from models.assessment_concern import AssessmentConcern
from models.product_attribute import ProductAttribute

class RecommendationError(Exception):
    """Base exception for recommendation-related errors."""


class AssessmentNotFoundError(RecommendationError):
    """Raised when the user has no assessment for the requested domain."""


def get_latest_assessment(user_id: int, domain: str) -> Assessment:
    """
    Retrieve the user's most recent assessment for a domain.

    Args:
        user_id: ID of the user.
        domain: Assessment domain: skin, hair, or scalp.

    Returns:
        The latest matching Assessment.

    Raises:
        ValueError: If the domain is invalid or user_id is invalid.
        AssessmentNotFoundError: If no matching assessment exists.
    """
    allowed_domains = {"skin", "hair", "scalp"}

    if domain not in allowed_domains:
        raise ValueError(
            "Domain must be one of: skin, hair, scalp."
        )

    if isinstance(user_id, bool) or not isinstance(user_id, int) or user_id <= 0:
        raise ValueError("user_id must be a positive integer.")

    statement = (
        select(Assessment)
        .where(
            Assessment.user_id == user_id,
            Assessment.domain == domain,
        )
        .order_by(
            Assessment.created_at.desc(),
            Assessment.id.desc(),
        )
        .limit(1)
    )

    assessment = db.session.scalar(statement)

    if assessment is None:
        raise AssessmentNotFoundError(
            f"No {domain} assessment was found for this user."
        )

    return assessment
def get_eligible_products(domain: str) -> list[Product]:
    """
    Retrieve active products that are not explicitly unavailable.

    Unknown availability is retained for further evaluation, but must
    not be represented as confirmed availability.
    """
    allowed_domains = {"skin", "hair", "scalp"}

    if domain not in allowed_domains:
        raise ValueError(
            "Domain must be one of: skin, hair, scalp."
        )

    statement = (
        select(Product)
        .where(
            Product.domain == domain,
            Product.is_active.is_(True),
            Product.availability_status != "unavailable",
        )
        .order_by(Product.id.asc())
    )

    return list(db.session.scalars(statement).all())

def filter_products_by_budget(
    products: list[Product],
    budget_amount: Decimal,
    budget_currency: str,
) -> list[Product]:
    """
    Return products whose known prices are within the specified budget.

    Products with unknown prices or mismatched currencies are excluded
    because affordability cannot be established reliably.
    """
    if budget_amount < 0:
        raise ValueError("Budget cannot be negative.")

    if not budget_currency or len(budget_currency) != 3:
        raise ValueError(
            "A valid three-letter budget currency is required."
        )

    eligible_products = []

    for product in products:
        if product.price_amount is None:
            continue

        if product.price_currency != budget_currency:
            continue

        if product.price_amount > budget_amount:
            continue

        eligible_products.append(product)

    return eligible_products

def find_matching_products(assessment: Assessment) -> list[Product]:
    """
    Find products with verified attributes matching an assessment's concerns.

    A product matches when it has a verified 'addresses_concern'
    attribute whose value matches a concern code from the assessment.
    """
    concerns_statement = (
        select(AssessmentConcern.concern_code)
        .where(
            AssessmentConcern.assessment_id == assessment.id,
            AssessmentConcern.domain == assessment.domain,
        )
        .distinct()
    )

    concern_codes = set(
        db.session.scalars(concerns_statement).all()
    )

    if not concern_codes:
        return []

    matching_statement = (
        select(Product)
        .join(
            ProductAttribute,
            ProductAttribute.product_id == Product.id,
        )
        .where(
            Product.domain == assessment.domain,
            Product.is_active.is_(True),
            Product.availability_status != "unavailable",
            ProductAttribute.attribute_name == "addresses_concern",
            ProductAttribute.is_verified.is_(True),
            ProductAttribute.attribute_value.in_(concern_codes),
        )
        .distinct()
        .order_by(Product.id.asc())
    )
    return list(db.session.scalars(matching_statement).all())



def get_recommendations(user_id: int, domain: str) -> list[Product]:
    """
    Generate recommendations using the latest assessment's budget.
    """
    user = db.session.get(User, user_id)

    if user is None or not user.is_active:
        raise ValueError("An active user is required.")

    assessment = get_latest_assessment(user_id, domain)

    if user.profile is None:
        raise ValueError("User profile is required for recommendations.")

    answers = getattr(assessment, "answers_json", None) or {}
    budget_key = f"{domain}_budget"
    assessment_budget = answers.get(budget_key)

    # Fall back to the profile budget if this assessment has no budget.
    if assessment_budget is None:
        budget_amount = Decimal(str(user.profile.budget_amount))
        budget_currency = user.profile.budget_currency
    else:
        try:
            budget_amount = Decimal(str(assessment_budget))
        except Exception as exc:
            raise ValueError(
                "Assessment budget must be a valid number."
            ) from exc

        if not budget_amount.is_finite() or budget_amount < 0:
            raise ValueError("Assessment budget must be non-negative.")

        budget_currency = "INR"

    matching_products = find_matching_products(assessment)

    eligible_products = [
        product
        for product in matching_products
        if product.is_active
        and product.availability_status != "unavailable"
    ]

    return filter_products_by_budget(
        eligible_products,
        budget_amount,
        budget_currency,
    )
