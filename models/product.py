from sqlalchemy.dialects.mysql import BIGINT, DATETIME

from extensions import db
from models.user import utc_now


class Product(db.Model):
    __tablename__ = "products"

    id = db.Column(
        BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )

    name = db.Column(db.String(200), nullable=False)
    brand = db.Column(db.String(120), nullable=True)

    domain = db.Column(db.String(20), nullable=False)
    category = db.Column(db.String(80), nullable=False)

    description = db.Column(db.Text, nullable=True)

    price_amount = db.Column(db.Numeric(10, 2), nullable=True)
    price_currency = db.Column(db.String(3), nullable=True)

    product_url = db.Column(db.String(2048), nullable=True)
    marketplace = db.Column(db.String(60), nullable=True)

    source_name = db.Column(db.String(120), nullable=False)
    source_url = db.Column(db.String(2048), nullable=True)

    availability_status = db.Column(
        db.String(20),
        nullable=False,
        default="unknown",
    )

    last_verified_at = db.Column(
        DATETIME(fsp=6),
        nullable=True,
    )

    is_active = db.Column(
        db.Boolean,
        nullable=False,
        default=True,
    )

    created_at = db.Column(
        DATETIME(fsp=6),
        nullable=False,
        default=utc_now,
    )

    updated_at = db.Column(
        DATETIME(fsp=6),
        nullable=False,
        default=utc_now,
        onupdate=utc_now,
    )

    __table_args__ = (
        db.Index(
            "ix_products_domain_category_active",
            "domain",
            "category",
            "is_active",
        ),
        db.Index(
            "ix_products_brand",
            "brand",
        ),
        db.Index(
            "ix_products_active",
            "is_active",
        ),
        db.CheckConstraint(
            "domain IN ('skin', 'hair', 'scalp')",
            name="ck_products_domain",
        ),
        db.CheckConstraint(
            "availability_status IN "
            "('unknown', 'available', 'unavailable')",
            name="ck_products_availability_status",
        ),
    )

    def __repr__(self):
        return (
            f"<Product id={self.id} "
            f"name={self.name!r} "
            f"domain={self.domain!r}>"
        )