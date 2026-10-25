
import sys
from pathlib import Path

# Add the project root to Python's import path.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from datetime import datetime, timezone
from decimal import Decimal

from app import create_app
from extensions import db
from models.product import Product
from models.product_attribute import ProductAttribute

PRODUCTS = [
    {
        "name": "Aziclear Soap-free Anti-Acne Facial Cleanser",
        "brand": "Aziclear",
        "domain": "skin",
        "category": "cleanser",
        "description": (
            "Soap-free facial cleanser listed for acne-prone "
            "and oily skin. Check the product page for details."
        ),
        "price_amount": Decimal("690.00"),
        "price_currency": "INR",
        "product_url": (
            "https://shop.trikonapharma.com/pages/"
            "trikona-aziclear-cleanser"
        ),
        "marketplace": "Official product store",
        "source_name": "Trikona Pharmaceuticals",
        "source_url": (
            "https://shop.trikonapharma.com/pages/"
            "trikona-aziclear-cleanser"
        ),
        "concerns": ["acne"],
    },
    {
        "name": (
            "Anti-Frizz Shampoo With Rice Protein "
            "& Hyaluronic Acid - 250 ml"
        ),
        "brand": "Bare Anatomy",
        "domain": "hair",
        "category": "shampoo",
        "description": (
            "Anti-frizz shampoo described for dry and frizzy hair. "
            "Check the product page for current details."
        ),
        "price_amount": Decimal("529.00"),
        "price_currency": "INR",
        "product_url": (
            "https://innovist.com/products/expert-anti-frizz-shampoo"
        ),
        "marketplace": "Brand online store",
        "source_name": "Bare Anatomy / Innovist",
        "source_url": (
            "https://innovist.com/products/expert-anti-frizz-shampoo"
        ),
        "concerns": ["frizz", "dryness"],
    },
    {
        "name": "Anti Dandruff Shampoo 3.5%",
        "brand": "Minimalist",
        "domain": "scalp",
        "category": "shampoo",
        "description": (
            "Anti-dandruff shampoo listed for flakes and itching. "
            "Check the product page for current details."
        ),
        "price_amount": Decimal("396.00"),
        "price_currency": "INR",
        "product_url": (
            "https://beminimalist.co/collections/new-launches/"
            "products/anti-dandruff-shampoo"
        ),
        "marketplace": "Brand online store",
        "source_name": "Minimalist",
        "source_url": (
            "https://beminimalist.co/collections/new-launches/"
            "products/anti-dandruff-shampoo"
        ),
        "concerns": ["flakes", "itching"],
    },
]


def upsert_product(data):
    """Insert a product or refresh its existing source-backed record."""
    product = db.session.scalar(
        db.select(Product).where(
            Product.product_url == data["product_url"]
        )
    )

    now = datetime.now(timezone.utc).replace(tzinfo=None)

    fields = {
        key: value
        for key, value in data.items()
        if key != "concerns"
    }

    if product is None:
        product = Product(
            **fields,
            availability_status="available",
            is_active=True,
            last_verified_at=now,
        )
        db.session.add(product)
        db.session.flush()
        action = "added"
    else:
        for key, value in fields.items():
            setattr(product, key, value)

        product.availability_status = "available"
        product.is_active = True
        product.last_verified_at = now
        db.session.flush()
        action = "updated"

    for concern_code in data["concerns"]:
        attribute = db.session.scalar(
            db.select(ProductAttribute).where(
                ProductAttribute.product_id == product.id,
                ProductAttribute.attribute_name == "addresses_concern",
                ProductAttribute.attribute_value == concern_code,
            )
        )

        if attribute is None:
            attribute = ProductAttribute(
                product_id=product.id,
                attribute_name="addresses_concern",
                attribute_value=concern_code,
            )
            db.session.add(attribute)

        attribute.source_name = data["source_name"]
        attribute.is_verified = True

    return action, product.name


def main():
    app = create_app()

    with app.app_context():
        try:
            for data in PRODUCTS:
                action, name = upsert_product(data)
                print(f"{action.title()}: {name}")

            db.session.commit()
            print(
                f"\nSeed completed successfully: "
                f"{len(PRODUCTS)} products processed."
            )

        except Exception:
            db.session.rollback()
            raise


if __name__ == "__main__":
    main()
