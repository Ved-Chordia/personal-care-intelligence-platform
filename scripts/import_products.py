"""Import source-backed products from a CSV file.

Usage:
    python scripts/import_products.py data/products_template.csv

Rows are upserted by product_url. Existing seed_products.py is intentionally
left unchanged. Availability defaults to "unknown"; the importer never
claims a product is currently available without an explicit CSV value.
"""

import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlparse

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app import create_app
from extensions import db
from models.product import Product
from models.product_attribute import ProductAttribute

ALLOWED_DOMAINS = {"skin", "hair", "scalp"}
ALLOWED_AVAILABILITY = {"unknown", "available", "unavailable"}
REQUIRED_COLUMNS = {
    "name", "brand", "domain", "category", "description",
    "price_amount", "price_currency", "product_url", "marketplace",
    "source_name", "source_url", "availability_status", "is_active",
    "concerns",
}


def clean(value):
    return (value or "").strip()


def parse_bool(value, row_number):
    value = clean(value).lower()
    if value in {"", "true", "1", "yes"}:
        return True
    if value in {"false", "0", "no"}:
        return False
    raise ValueError(f"Row {row_number}: is_active must be true or false")


def validate_http_url(value, field, row_number, required=False):
    if not value:
        if required:
            raise ValueError(f"Row {row_number}: {field} is required")
        return
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError(f"Row {row_number}: {field} must be an http(s) URL")


def parse_row(row, row_number):
    data = {key: clean(value) for key, value in row.items()}
    missing = [key for key in REQUIRED_COLUMNS if key not in data]
    if missing:
        raise ValueError(f"CSV is missing columns: {', '.join(sorted(missing))}")

    for field in ("name", "domain", "category", "source_name", "product_url"):
        if not data[field]:
            raise ValueError(f"Row {row_number}: {field} is required")

    if data["domain"] not in ALLOWED_DOMAINS:
        raise ValueError(f"Row {row_number}: domain must be skin, hair, or scalp")

    status = data["availability_status"] or "unknown"
    if status not in ALLOWED_AVAILABILITY:
        raise ValueError(f"Row {row_number}: invalid availability_status")

    validate_http_url(data["product_url"], "product_url", row_number, required=True)
    validate_http_url(data["source_url"], "source_url", row_number)

    price = None
    if data["price_amount"]:
        try:
            price = Decimal(data["price_amount"])
            if price < 0:
                raise ValueError
        except (InvalidOperation, ValueError):
            raise ValueError(f"Row {row_number}: price_amount must be a non-negative number")
    currency = data["price_currency"].upper() or None
    if currency and len(currency) != 3:
        raise ValueError(f"Row {row_number}: price_currency must be a 3-letter code")
    if price is not None and not currency:
        raise ValueError(f"Row {row_number}: price_currency is required when price_amount is set")

    concerns = [item.strip().lower() for item in data["concerns"].split("|") if item.strip()]
    return {
        "name": data["name"],
        "brand": data["brand"] or None,
        "domain": data["domain"],
        "category": data["category"],
        "description": data["description"] or None,
        "price_amount": price,
        "price_currency": currency,
        "product_url": data["product_url"],
        "marketplace": data["marketplace"] or None,
        "source_name": data["source_name"],
        "source_url": data["source_url"] or None,
        "availability_status": status,
        "is_active": parse_bool(data["is_active"], row_number),
        "concerns": concerns,
    }


def import_csv(csv_path):
    with Path(csv_path).open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames:
            raise ValueError("CSV is empty or has no header row")
        missing = REQUIRED_COLUMNS - set(reader.fieldnames)
        if missing:
            raise ValueError(f"CSV is missing columns: {', '.join(sorted(missing))}")

        rows = []
        seen_urls = set()
        for row_number, row in enumerate(reader, start=2):
            if not any(clean(value) for value in row.values()):
                continue
            data = parse_row(row, row_number)
            if data["product_url"] in seen_urls:
                raise ValueError(f"Row {row_number}: duplicate product_url in CSV")
            seen_urls.add(data["product_url"])
            rows.append(data)

    app = create_app()
    with app.app_context():
        added = updated = 0
        try:
            for data in rows:
                product = db.session.scalar(
                    db.select(Product).where(Product.product_url == data["product_url"])
                )
                concerns = data.pop("concerns")
                if product is None:
                    product = Product(**data)
                    db.session.add(product)
                    db.session.flush()
                    added += 1
                else:
                    for key, value in data.items():
                        setattr(product, key, value)
                    updated += 1

                # Only CSV-provided concern mappings are added/verified.
                for concern in concerns:
                    attribute = db.session.scalar(
                        db.select(ProductAttribute).where(
                            ProductAttribute.product_id == product.id,
                            ProductAttribute.attribute_name == "addresses_concern",
                            ProductAttribute.attribute_value == concern,
                        )
                    )
                    if attribute is None:
                        attribute = ProductAttribute(
                            product_id=product.id,
                            attribute_name="addresses_concern",
                            attribute_value=concern,
                        )
                        db.session.add(attribute)
                    attribute.source_name = product.source_name
                    attribute.is_verified = True

            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

    print(f"Import complete: {added} added, {updated} updated, {len(rows)} total.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python scripts/import_products.py <csv_path>")
    import_csv(sys.argv[1])
