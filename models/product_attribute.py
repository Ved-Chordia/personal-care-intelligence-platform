from sqlalchemy.dialects.mysql import BIGINT, DATETIME

from extensions import db
from models.user import utc_now


class ProductAttribute(db.Model):
    __tablename__ = "product_attributes"

    id = db.Column(
        BIGINT(unsigned=True),
        primary_key=True,
        autoincrement=True,
    )

    product_id = db.Column(
        BIGINT(unsigned=True),
        db.ForeignKey("products.id", ondelete="CASCADE"),
        nullable=False,
    )

    attribute_name = db.Column(db.String(80), nullable=False)
    attribute_value = db.Column(db.String(255), nullable=False)

    source_name = db.Column(db.String(120), nullable=True)

    is_verified = db.Column(
        db.Boolean,
        nullable=False,
        default=False,
    )

    created_at = db.Column(
        DATETIME(fsp=6),
        nullable=False,
        default=utc_now,
    )

    product = db.relationship(
        "Product",
        backref=db.backref("attributes", cascade="all, delete-orphan"),
    )

    __table_args__ = (
        db.UniqueConstraint(
            "product_id",
            "attribute_name",
            "attribute_value",
            name="uq_product_attribute_value",
        ),
        db.Index(
            "ix_product_attributes_product_id",
            "product_id",
        ),
        db.Index(
            "ix_product_attributes_name_value",
            "attribute_name",
            "attribute_value",
        ),
    )

    def __repr__(self):
        return (
            f"<ProductAttribute product_id={self.product_id} "
            f"name={self.attribute_name!r} "
            f"value={self.attribute_value!r}>"
        )