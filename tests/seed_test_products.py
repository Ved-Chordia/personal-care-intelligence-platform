import sys
from pathlib import Path
from decimal import Decimal

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import create_app
from config import TestConfig
from extensions import db
from models.product import Product
from models.product_attribute import ProductAttribute


def seed_test_products():
    app = create_app(TestConfig)

    with app.app_context():
        database_name = db.engine.url.database

        if database_name != "personal_care_test_db":
            raise RuntimeError(
                f"Unsafe database target: {database_name}. "
                "Test products may only be seeded into "
                "personal_care_test_db."
            )

        test_products = [
            {
                "name": "Test Gentle Cleanser",
                "brand": "Demo Brand",
                "domain": "skin",
                "category": "cleanser",
                "description": "Sample product for recommendation testing.",
                "price_amount": Decimal("250.00"),
                "price_currency": "INR",
                "source_name": "Test Dataset",
                "availability_status": "available",
                "attributes": [
                    ("addresses_concern", "acne"),
                    ("product_type", "cleanser"),
                ],
            },
            {
                "name": "Test Moisturizer",
                "brand": "Demo Brand",
                "domain": "skin",
                "category": "moisturizer",
                "description": "Sample moisturizer for recommendation testing.",
                "price_amount": Decimal("350.00"),
                "price_currency": "INR",
                "source_name": "Test Dataset",
                "availability_status": "available",
                "attributes": [
                    ("addresses_concern", "dry_skin"),
                    ("product_type", "moisturizer"),
                ],
            },
        ]

        for item in test_products:
            existing = db.session.scalar(
                db.select(Product).where(
                    Product.name == item["name"],
                    Product.brand == item["brand"],
                )
            )

            if existing:
                print(f"Already exists: {item['name']}")
                continue

            attributes = item["attributes"]
            product_data = {
                key: value
                for key, value in item.items()
                    if key != "attributes"
            }
            product = Product(**product_data)
            db.session.add(product)
            db.session.flush()

            for attribute_name, attribute_value in attributes:
                attribute = ProductAttribute(
                    product_id=product.id,
                    attribute_name=attribute_name,
                    attribute_value=attribute_value,
                    source_name="Test Dataset",
                    is_verified=False,
                )
                db.session.add(attribute)

            print(f"Added test product: {product.name}")

        db.session.commit()
        print("Test product seeding completed.")


if __name__ == "__main__":
    seed_test_products()
