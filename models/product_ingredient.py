from sqlalchemy.dialects.mysql import BIGINT, DATETIME

from extensions import db
from models.user import utc_now


class ProductIngredient(db.Model):
    __tablename__ = "product_ingredients"

    product_id = db.Column(
        BIGINT(unsigned=True),
        db.ForeignKey("products.id", ondelete="CASCADE"),
        primary_key=True,
    )

    ingredient_id = db.Column(
        BIGINT(unsigned=True),
        db.ForeignKey("ingredients.id", ondelete="RESTRICT"),
        primary_key=True,
    )

    source_name = db.Column(
        db.String(120),
        nullable=True,
    )

    source_url = db.Column(
        db.String(2048),
        nullable=True,
    )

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

    ingredient = db.relationship("Ingredient")
    product = db.relationship("Product")

    __table_args__ = (
        db.Index(
            "ix_product_ingredients_ingredient_id",
            "ingredient_id",
        ),
    )

    def __repr__(self):
        return (
            f"<ProductIngredient product_id={self.product_id} "
            f"ingredient_id={self.ingredient_id}>"
        )
